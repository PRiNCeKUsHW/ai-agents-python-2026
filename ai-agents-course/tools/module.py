"""Render, assemble and validate a whole module.

usage:
  python tools/module.py render 1 [lesson ...]   # render lesson videos (skips ones that are up to date)
  python tools/module.py assemble 1              # full module video, merged captions, YouTube chapters
  python tools/module.py validate 1              # checks everything and writes validation-report.md
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STUDIO = ROOT / "studio"
VENV_BIN = ".venv/Scripts" if sys.platform == "win32" else ".venv/bin"  # relative to each project folder
VENV_PY = ROOT / VENV_BIN / ("python.exe" if sys.platform == "win32" else "python")


def module_dir(m):
    return next((ROOT / "modules").glob(f"module-{m:02d}-*"))


def lesson_ids(m):
    return sorted(int(p.stem.split("-")[1]) for p in (module_dir(m) / "scripts").glob("lesson-*.yaml"))


def data(m, lesson):
    return json.loads((STUDIO / f"src/data/m{m:02d}-l{lesson:02d}.json").read_text())


def stamp(t):
    t = int(t)
    h, rem = divmod(t, 3600)
    mnt, s = divmod(rem, 60)
    return f"{h}:{mnt:02d}:{s:02d}" if h else f"{mnt:02d}:{s:02d}"


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                          "stream=codec_type,codec_name,width,height,r_frame_rate,sample_rate,channels",
                          "-show_entries", "format=duration", "-of", "json", str(path)],
                         capture_output=True, text=True, check=True).stdout
    return json.loads(out)


# ---------------------------------------------------------------- render
def render(m, lessons):
    out_dir = module_dir(m) / "renders"
    out_dir.mkdir(exist_ok=True)
    for lesson in lessons or lesson_ids(m):
        src = STUDIO / f"src/data/m{m:02d}-l{lesson:02d}.json"
        out = out_dir / f"lesson-{lesson:02d}.mp4"
        if out.exists() and out.stat().st_mtime > src.stat().st_mtime:
            print(f"lesson {lesson}: up to date")
            continue
        start = time.time()
        tmp = out.with_suffix(".partial.mp4")
        subprocess.run(["npx", "remotion", "render", "src/index.ts", f"m{m:02d}-l{lesson:02d}", str(tmp),
                        "--codec=h264", "--crf=18", "--audio-codec=aac", "--audio-bitrate=192k",
                        "--log=error"], cwd=STUDIO, check=True)
        tmp.replace(out)
        print(f"lesson {lesson}: rendered in {(time.time() - start) / 60:.1f} min -> {out}")


# ---------------------------------------------------------------- assemble
def srt_blocks(path):
    for block in re.split(r"\n\s*\n", path.read_text(encoding="utf-8").strip()):
        lines = block.splitlines()
        if len(lines) >= 3:
            yield lines[1], lines[2:]


def to_sec(ts):
    h, mm, rest = ts.strip().split(":")
    s, ms = rest.split(",")
    return int(h) * 3600 + int(mm) * 60 + int(s) + int(ms) / 1000


def to_ts(t):
    ms = round(t * 1000)
    h, ms = divmod(ms, 3_600_000)
    mm, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{mm:02d}:{s:02d},{ms:03d}"


def assemble(m):
    mdir = module_dir(m)
    renders = mdir / "renders"
    lessons = lesson_ids(m)
    offset, subs, chapters, lesson_chapters = 0.0, [], [], {}
    for lesson in lessons:
        mp4 = renders / f"lesson-{lesson:02d}.mp4"
        d = data(m, lesson)
        dur = float(probe(mp4)["format"]["duration"])
        lesson_chapters[lesson] = [f"{stamp(c['t'])} {c['title']}" for c in d["chapters"]]
        for c in d["chapters"]:
            title = f"L{lesson} · {d['title']}" if c["t"] == 0 else c["title"]
            chapters.append((offset + c["t"], title))
        for times, text in srt_blocks(mdir / f"captions/lesson-{lesson:02d}.srt"):
            a, b = (to_sec(x) for x in times.split("-->"))
            subs.append((a + offset, b + offset, text))
        offset += dur
    listing = renders / "concat.txt"
    listing.write_text("".join(f"file 'lesson-{n:02d}.mp4'\n" for n in lessons))
    full = renders / f"module-{m:02d}-full.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(listing),
                    "-c", "copy", "-movflags", "+faststart", str(full)], check=True)
    listing.unlink()
    (mdir / f"captions/module-{m:02d}-full.srt").write_text(
        "\n".join(f"{i}\n{to_ts(a)} --> {to_ts(b)}\n" + "\n".join(t) + "\n" for i, (a, b, t) in enumerate(subs, 1)),
        encoding="utf-8")
    # YouTube needs >= 10 s between chapters: merge chapters that are too close
    yt, last = [], -99.0
    for t, title in chapters:
        if t - last >= 10:
            yt.append((t, title))
            last = t
    (renders / "chapters.json").write_text(json.dumps(
        {"full": [{"t": round(t, 2), "title": x} for t, x in yt], "lessons": lesson_chapters}, indent=2))
    print(f"{full.name}: {stamp(offset)}, {len(yt)} chapters, {len(subs)} captions")
    return yt


# ---------------------------------------------------------------- validate
# documented commands each project must pass from a fresh install ({bin} = the venv's bin folder)
# extra install steps a project's README asks for, run after `pip install -r requirements.txt`
PROJECT_SETUP = {
    # Module 0 keeps requirements.txt to the app's own package (as `pip freeze` showed in the lesson);
    # its README installs the test runner separately.
    "my-first-repo": [("pip install pytest (README)",
                       "{bin}/pip install -q --disable-pip-version-check pytest==9.2.0")],
}

PROJECT_CHECKS = {
    "my-first-repo": [
        ("hello.py Riya", "{bin}/python hello.py Riya | grep -qx 'Hello, Riya!'"),
        ("check_setup before git init (5/6, exit 1)",
         "cp .env.example .env && . {bin}/activate && out=$(python check_setup.py); code=$?; "
         "echo \"$out\" | grep -q '5/6 checks passed' && test $code -eq 1"),
        ("check_setup after git init (6/6, exit 0)",
         "git init -q && . {bin}/activate && python check_setup.py | grep -q '6/6 checks passed'"),
        ("show_config hides the key",
         "{bin}/python show_config.py | grep -q 'value hidden' "
         "&& ! {bin}/python show_config.py | grep -q paste-your"),
        (".gitignore keeps .env and .venv out of a commit",
         r"git check-ignore -q .env && git check-ignore -q .venv && git add -A && ! git diff --cached --name-only | grep -qE '^\.env$|^\.venv/'"),
    ],
    "restricted-files": [
        ("mypy --strict", "{bin}/mypy --strict --no-incremental restricted_files tests"),
        ("uv sync + uv run pytest (README)",
         "env -u UV_NATIVE_TLS UV_SYSTEM_CERTS=1 uv sync -q && env -u UV_NATIVE_TLS UV_SYSTEM_CERTS=1 uv run pytest -q"),
        ("demo: real stdio session, 6 attacks refused",
         "test $({bin}/python -m restricted_files demo | grep -c '^REFUSED ') -eq 6"),
        ("demo: secret and outside file never shown",
         "! {bin}/python -m restricted_files demo | grep -qE 'fake-not-a-real-secret|private:'"),
        ("demo: note saved, overwrite refused",
         "out=$({bin}/python -m restricted_files demo) && echo \"$out\" | grep -q 'saved notes:summary.md' && "
         "echo \"$out\" | grep -q 'again: refused'"),
        ("serve with a missing folder exits 2",
         "{bin}/python -m restricted_files serve --read docs=/no/such/dir; test $? -eq 2"),
    ],
    "resilient-agent": [
        ("mypy --strict", "{bin}/mypy --strict --no-incremental resilient_agent"),
        ("uv sync + uv run pytest (README)",
         "env -u UV_NATIVE_TLS UV_SYSTEM_CERTS=1 uv sync -q && env -u UV_NATIVE_TLS UV_SYSTEM_CERTS=1 uv run pytest -q"),
        ("demo outage: fallback, breaker opens, provider skipped",
         "{bin}/python -m resilient_agent demo outage | grep 'reason=circuit open' > /dev/null"),
        ("demo rate-limit: waits the retry-after", "{bin}/python -m resilient_agent demo rate-limit | grep 'wait=2$' > /dev/null"),
        ("demo escalate: small -> large", "{bin}/python -m resilient_agent demo escalate | grep 'action=escalate' > /dev/null"),
        ("demo budget refuses (exit 1)", "{bin}/python -m resilient_agent demo budget | grep budget_stop > /dev/null; "
                                         "{bin}/python -m resilient_agent demo budget > /dev/null; test $? -eq 1"),
        ("demo --json is valid JSON lines",
         "{bin}/python -m resilient_agent demo normal --json | grep '^{{' | python3 -c "
         "'import sys,json; [json.loads(l) for l in sys.stdin]'"),
    ],
    "python-ai-toolkit": [
        ("mypy", "{bin}/mypy --no-incremental toolkit"),
        ("validate sample (exit 0)", "{bin}/python -m toolkit validate data/usage_sample.json"),
        ("validate broken (exit 1)", "{bin}/python -m toolkit validate data/usage_broken.json; test $? -eq 1"),
        ("report md", "{bin}/python -m toolkit report data/usage_sample.json | grep -q 'Requests: 10'"),
        ("report json --out", "{bin}/python -m toolkit report data/usage_sample.json --format json "
                              "--out reports/u.json && python3 -m json.tool reports/u.json > /dev/null"),
    ],
    "ai-study-assistant": [
        ("mypy", "{bin}/mypy --no-incremental study"),
        ("explain (offline)", "{bin}/python -m study explain recursion 2>&1 | grep -q 'stop: end_turn'"),
        ("quiz --out + grade", "{bin}/python -m study quiz loops --count 2 --out q/q.json --answers A,B "
                               "| grep -q 'Score: 2/2' && python3 -m json.tool q/q.json > /dev/null"),
        ("chat keeps history", "printf 'hi\\nagain\\n' | {bin}/python -m study chat | grep -q 'carried 2 earlier'"),
        ("retry then succeed", "STUDY_FAKE_FAIL=429,500 {bin}/python -m study explain x 2>&1 | grep -q end_turn"),
        ("clean error (exit 1)", "STUDY_FAKE_FAIL=401 {bin}/python -m study explain x; test $? -eq 1"),
    ],
    "ai-resume-analyzer": [
        ("mypy", "{bin}/mypy --no-incremental resume"),
        ("analyze md", "{bin}/python -m resume analyze data/resume_sam.md data/job_backend.md "
                       "| grep -q 'Must-have match: 5/6 (83%)'"),
        ("analyze json --out", "{bin}/python -m resume analyze data/resume_sam.md data/job_backend.md "
                               "--format json --out reports/s.json && python3 -m json.tool reports/s.json > /dev/null"),
        ("eval v1,v2", "{bin}/python -m resume eval --versions v1,v2 | grep -c 'total 21/22' | grep -q 2"),
        ("grounding drops invented", "RESUME_FAKE_FAIL=invented {bin}/python -m resume extract data/resume_sam.md "
                                     "2>&1 | grep -q 'ignored (not in the resume): COBOL'"),
        ("clean error (exit 1)", "RESUME_FAKE_FAIL=invalid {bin}/python -m resume extract data/resume_sam.md; "
                                 "test $? -eq 1"),
    ],
    "smart-calculator-agent": [
        ("mypy", "{bin}/mypy --no-incremental calc_agent"),
        ("calc tool", "{bin}/python -m calc_agent calc '(18 * 1.15) / 3' | grep -qx 6.9"),
        ("calc refuses code (exit 1)", "{bin}/python -m calc_agent calc \"__import__('os')\"; test $? -eq 1"),
        ("multi-step ask", "{bin}/python -m calc_agent ask 'What is 18 * 1.15 and 42.195 km to mi?' "
                           "| grep -q 'observe  = 26.2188 mi'"),
        ("tool error recovery", "CALC_FAKE_FAIL=badexpr {bin}/python -m calc_agent ask 'What is 18 * 1.15?' "
                                "| grep -q 'observe  = 20.7'"),
        ("step limit (exit 1)", "CALC_FAKE_FAIL=loop {bin}/python -m calc_agent ask '2 + 2' --max-steps 2; "
                                "test $? -eq 1"),
    ],
    "productivity-agent": [
        ("mypy", "{bin}/mypy --no-incremental productivity"),
        ("parallel tool calls", "rm -f /tmp/pa-check.json; PROD_DATA=/tmp/pa-check.json {bin}/python -m productivity "
                                "ask 'add task A and add task B' | grep -c 'turn 1  act' | grep -qx 2"),
        ("validation recovery", "PROD_DATA=/tmp/pa-check.json PROD_FAKE_FAIL=badinput {bin}/python -m productivity "
                                "ask 'add task C' | grep -q 'observe  ! Error: invalid input'"),
        ("declined delete keeps the task", "printf 'n\\n' | PROD_DATA=/tmp/pa-check.json {bin}/python -m productivity "
                                           "ask 'delete task 1' >/dev/null && PROD_DATA=/tmp/pa-check.json "
                                           "{bin}/python -m productivity tasks | grep -q '1. A'"),
        ("read-only blocks writes", "PROD_DATA=/tmp/pa-check.json {bin}/python -m productivity ask 'add task D' "
                                    "--read-only | grep -q 'read-only mode'"),
        ("timeout", "PROD_DATA=/tmp/pa-check.json PROD_FAKE_SLOW=search_notes {bin}/python -m productivity "
                    "ask 'search notes for wifi' | grep -q 'timed out after 2 s'"),
    ],
    "study-companion": [
        ("mypy --strict", "{bin}/mypy --no-incremental --strict companion"),
        ("facts saved with tools", "rm -rf /tmp/sc-check; COMP_HOME=/tmp/sc-check {bin}/python -m companion ask "
                                   "'My name is Anuj and I find recursion hard' --session mon | grep -c "
                                   "'memory   remember_fact' | grep -qx 2"),
        ("next session remembers", "COMP_HOME=/tmp/sc-check {bin}/python -m companion ask \"What's my name?\" "
                                   "--session tue | grep -q 'Your name is Anuj.'"),
        ("secrets refused", "COMP_HOME=/tmp/sc-check {bin}/python -m companion ask 'Remember that my password "
                            "is hunter2' | grep -q 'never store'"),
        ("users isolated", "COMP_HOME=/tmp/sc-check {bin}/python -m companion --user riya ask \"What's my "
                           "name?\" | grep -q \"don't know your name\""),
        ("summary above the limit", "COMP_HOME=/tmp/sc-check COMP_SUMMARIZE_AT=100 COMP_KEEP_TURNS=1 {bin}/python -m companion "
                                    "ask 'Explain loops' --session mon 2>&1 | grep -q 'old messages summarized'"),
        ("delete-me removes all", "COMP_HOME=/tmp/sc-check {bin}/python -m companion delete-me --yes && "
                                  "COMP_HOME=/tmp/sc-check {bin}/python -m companion memory | grep -qx 'no facts yet'"),
    ],
}
# project checks run offline and reproducibly: no real key, proxy or scripted failures
CHECK_ENV = {k: v for k, v in os.environ.items()
             if not k.startswith(("ANTHROPIC_", "STUDY_", "TOOLKIT_", "RESUME_", "CALC_", "PROD_", "COMP_"))}

def run(cmd, cwd, **kw):
    if isinstance(cmd, str) and sys.platform == "win32":
        # the shell steps need POSIX sh (Git Bash), not cmd.exe; python3 there is the Microsoft Store stub
        cmd = ["bash", "-c", cmd.replace("python3 ", "python ")]
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, shell=isinstance(cmd, str), **kw)


def validate(m):
    mdir = module_dir(m)
    results, problems = [], []

    def check(name, ok, detail=""):
        results.append((name, ok, detail))
        if not ok:
            problems.append(f"{name}: {detail}")

    lessons = lesson_ids(m)
    for lesson in lessons:
        d = data(m, lesson)
        tag = f"lesson {lesson}"
        audio = STUDIO / "public" / d["audio"]
        srt = mdir / f"captions/lesson-{lesson:02d}.srt"
        mp4 = mdir / f"renders/lesson-{lesson:02d}.mp4"
        check(f"{tag} narration audio", audio.exists() and audio.stat().st_size > 100_000, str(audio.name))
        caps = list(srt_blocks(srt)) if srt.exists() else []
        times = [tuple(to_sec(x) for x in t.split("-->")) for t, _ in caps]
        ordered = all(a < b for a, b in times) and all(times[i][1] <= times[i + 1][0] + 1e-6
                                                       for i in range(len(times) - 1))
        within = bool(times) and times[-1][1] <= d["durationInFrames"] / d["fps"]
        check(f"{tag} captions", bool(caps) and ordered and within, f"{len(caps)} cues, ordered={ordered}")
        if not mp4.exists():
            check(f"{tag} video", False, "not rendered")
            continue
        info = probe(mp4)
        v = next(s for s in info["streams"] if s["codec_type"] == "video")
        a = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
        dur = float(info["format"]["duration"])
        expected = d["durationInFrames"] / d["fps"]
        check(f"{tag} video format", v["codec_name"] == "h264" and (v["width"], v["height"]) == (1920, 1080)
              and v["r_frame_rate"] == "60/1", f"{v['codec_name']} {v['width']}x{v['height']} {v['r_frame_rate']}")
        check(f"{tag} audio track", a is not None and a["codec_name"] == "aac",
              f"{a['codec_name']} {a['sample_rate']} Hz {a['channels']} ch" if a else "missing")
        check(f"{tag} duration", abs(dur - expected) < 0.5, f"{stamp(dur)} (timeline {expected:.1f} s)")
        black = run(["ffmpeg", "-v", "info", "-i", str(mp4), "-vf", "blackdetect=d=0.5:pix_th=0.02",
                     "-an", "-f", "null", "-"], ROOT).stderr
        n_black = black.count("black_start")
        check(f"{tag} no black frames", n_black == 0, f"{n_black} black segments")
        loud = run(["ffmpeg", "-v", "info", "-i", str(mp4), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"],
                   ROOT).stderr
        lufs = re.findall(r"I:\s+(-?[\d.]+) LUFS", loud)
        peak = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", loud)
        il = float(lufs[-1]) if lufs else -99
        tp = float(peak[-1]) if peak else 99
        check(f"{tag} loudness", -18 <= il <= -14 and tp <= -0.5, f"{il} LUFS, true peak {tp} dBFS")
        silent = run(["ffmpeg", "-v", "info", "-i", str(mp4), "-vn", "-af", "silencedetect=n=-45dB:d=6",
                      "-f", "null", "-"], ROOT).stderr.count("silence_start")
        check(f"{tag} no long silences", silent == 0, f"{silent} gaps of 6 s+ below -45 dB")

    full = mdir / f"renders/module-{m:02d}-full.mp4"
    check("full module video", full.exists(), full.name)
    thumb = mdir / f"assets/thumbnail-module-{m:02d}.png"
    check("thumbnail", thumb.exists(), thumb.name)
    for f in ["README.md", "lesson-plan.md", "quiz.md", "youtube.md"]:
        check(f"{f} present", (mdir / f).exists(), f)

    # the project: fresh virtual environment, documented install, tests, type check, documented commands
    for proj in sorted((mdir / "project").iterdir()):
        with tempfile.TemporaryDirectory() as tmp:
            work = Path(tmp) / proj.name
            shutil.copytree(proj, work, ignore=shutil.ignore_patterns(".venv", "__pycache__", ".pytest_cache",
                                                                     ".mypy_cache"))
            steps = [
                ("venv + pip install -r requirements.txt",
                 f"python3 -m venv .venv && {VENV_BIN}/pip install -q --disable-pip-version-check -r requirements.txt"),
            ] + [(name, cmd.format(bin=VENV_BIN)) for name, cmd in PROJECT_SETUP.get(proj.name, [])] + [
                ("pytest", f"{VENV_BIN}/python -m pytest -q -p no:cacheprovider"),
            ] + [(name, cmd.format(bin=VENV_BIN)) for name, cmd in PROJECT_CHECKS.get(proj.name, [])]
            for name, cmd in steps:
                p = run(cmd, work, timeout=600, env=CHECK_ENV)
                tail = (p.stdout + p.stderr).strip().splitlines()[-1:] if (p.stdout + p.stderr).strip() else [""]
                check(f"project {proj.name}: {name}", p.returncode == 0, tail[0][:120])

    passed = sum(ok for _, ok, _ in results)
    lines = [f"# Module {m} validation report", "",
             f"Generated {datetime.now(timezone.utc):%Y-%m-%d %H:%M UTC}. {passed}/{len(results)} checks passed.", "",
             "| Check | Result | Detail |", "|---|---|---|"]
    lines += [f"| {n} | {'PASS' if ok else 'FAIL'} | {d} |" for n, ok, d in results]
    (mdir / "validation-report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines[2:3]))
    for p in problems:
        print("FAIL", p)
    return not problems


if __name__ == "__main__":
    action, m = sys.argv[1], int(sys.argv[2])
    if action == "render":
        render(m, [int(x) for x in sys.argv[3:]])
    elif action == "assemble":
        assemble(m)
    elif action == "validate":
        sys.exit(0 if validate(m) else 1)
