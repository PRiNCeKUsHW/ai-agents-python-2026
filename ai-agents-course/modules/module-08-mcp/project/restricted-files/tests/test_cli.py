from __future__ import annotations

import subprocess
import sys
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent


def run(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "restricted_files", *args],
        cwd=PROJECT, capture_output=True, text=True, timeout=60,
    )


def test_demo_talks_to_a_real_subprocess_server() -> None:
    proc = run("demo")
    assert proc.returncode == 0, proc.stderr
    out = proc.stdout
    assert "connected to restricted-files over stdio" in out
    assert out.count("REFUSED ") == 6
    assert "ALLOWED?!" not in out
    assert "saved notes:summary.md" in out
    assert "fake-not-a-real-secret" not in out and "private:" not in out


def test_serve_rejects_a_bad_folder() -> None:
    proc = run("serve", "--read", "docs=/no/such/folder")
    assert proc.returncode == 2
    assert "error:" in proc.stderr
