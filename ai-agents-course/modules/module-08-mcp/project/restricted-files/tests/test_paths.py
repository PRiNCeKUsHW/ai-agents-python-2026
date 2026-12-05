from __future__ import annotations

from pathlib import Path

import pytest

from restricted_files import Policy, Refused, make_policy, safe_path


@pytest.mark.parametrize(
    ("path", "reason"),
    [
        ("../outside.txt", "'..'"),
        ("team/../../outside.txt", "'..'"),
        ("..\\outside.txt", "'..'"),
        ("/etc/passwd", "absolute"),
        ("C:/Windows/win.ini", "absolute"),
        (".env", "protected"),
        ("team/.git/config", "protected"),
        ("shortcut.txt", "outside the allowed folder"),
        ("guide\x00.md", "NUL"),
    ],
)
def test_attacks_are_refused(policy: Policy, path: str, reason: str) -> None:
    with pytest.raises(Refused, match=reason):
        safe_path(policy, "docs", path)


def test_allowed_paths_resolve_inside_the_folder(policy: Policy, folders: tuple[Path, Path]) -> None:
    docs, _ = folders
    assert safe_path(policy, "docs", "guide.md") == docs.resolve() / "guide.md"
    assert safe_path(policy, "docs", "team/roster.md") == docs.resolve() / "team" / "roster.md"
    assert safe_path(policy, "docs", "") == docs.resolve()


def test_a_symlink_that_stays_inside_is_allowed(policy: Policy, folders: tuple[Path, Path]) -> None:
    docs, _ = folders
    (docs / "latest.md").symlink_to(docs / "guide.md")
    assert safe_path(policy, "docs", "latest.md") == docs.resolve() / "guide.md"


def test_a_symlink_to_a_secret_inside_is_refused(policy: Policy, folders: tuple[Path, Path]) -> None:
    docs, _ = folders
    (docs / "harmless.txt").symlink_to(docs / ".env")
    with pytest.raises(Refused, match="protected"):
        safe_path(policy, "docs", "harmless.txt")


def test_unknown_folder_and_read_only_folder(policy: Policy) -> None:
    with pytest.raises(Refused, match="unknown folder 'home'"):
        safe_path(policy, "home", "a.txt")
    with pytest.raises(Refused, match="read-only"):
        safe_path(policy, "docs", "new.md", write=True)
    safe_path(policy, "notes", "new.md", write=True)


def test_policy_needs_valid_existing_folders(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="NAME=PATH"):
        make_policy(["docs"])
    with pytest.raises(ValueError, match="at least one folder"):
        make_policy([])
    with pytest.raises(FileNotFoundError):
        make_policy([f"docs={tmp_path / 'missing'}"])
    with pytest.raises(ValueError, match="used twice"):
        make_policy([f"docs={tmp_path}", f"docs={tmp_path}"])


def test_denied_names_ignore_case(policy: Policy) -> None:
    assert policy.is_denied(".ENV")
    assert policy.is_denied("server.PEM")
    assert policy.is_denied("my_secret_plan.txt")
    assert not policy.is_denied("guide.md")
