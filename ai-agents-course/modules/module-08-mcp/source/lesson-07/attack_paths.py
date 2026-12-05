# attack_paths.py: the same attacks against a naive check and against the project's safe_path
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "project" / "restricted-files"))
from restricted_files import Refused, make_policy, safe_path  # noqa: E402


def naive(root: Path, relative: str) -> Path:
    """Looks safe. It is not: a text prefix check, and symlinks are never followed."""
    target = root / relative
    if not str(target).startswith(str(root)):
        raise Refused("outside")
    return target


with tempfile.TemporaryDirectory() as tmp:
    base = Path(tmp).resolve()
    docs = base / "docs"
    docs.mkdir()
    (docs / "guide.md").write_text("ok\n")
    (docs / ".env").write_text("DEMO_TOKEN=fake\n")
    (base / "docs-private").mkdir()
    (base / "docs-private" / "pay.txt").write_text("salaries\n")
    (docs / "shortcut.txt").symlink_to(base / "docs-private" / "pay.txt")
    policy = make_policy([f"docs={docs}"])

    attacks = ["guide.md", "../docs-private/pay.txt", "shortcut.txt", ".env",
               "/etc/passwd", "./../docs-private/pay.txt"]
    print(f"{'path':26} {'naive':10} safe_path")
    for path in attacks:
        try:
            found = naive(docs, path)
            leak = "allowed" if found.read_text() == "ok\n" else "LEAK"
        except (Refused, OSError):
            leak = "blocked"
        try:
            safe_path(policy, "docs", path)
            safe = "allowed"
        except Refused as err:
            safe = f"refused: {err}"
        print(f"{path:26} {leak:10} {safe}")
