import os
import subprocess
from datetime import date

import collect


def make_repo(root, name, commits):
    """commits: list of (subject, iso_date)."""
    repo = root / name
    repo.mkdir()
    run = lambda *a, **env: subprocess.run(["git", "-C", str(repo), *a], check=True, capture_output=True,
                                           env={**os.environ, **env})
    run("init", "-q", "-b", "main")
    run("remote", "add", "origin", f"https://github.com/someone/{name}.git")
    for i, (subject, when) in enumerate(commits):
        (repo / f"f{i}.txt").write_text(subject)
        run("add", "-A")
        run("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", subject,
            GIT_AUTHOR_DATE=when, GIT_COMMITTER_DATE=when)
    return repo


def test_only_commits_after_since(tmp_path):
    make_repo(tmp_path, "a", [("first", "2026-11-20T10:00:00+08:00"), ("second", "2026-12-03T10:00:00+08:00")])
    assert collect.changes(tmp_path, date(2026, 12, 1), lambda url: True) == {"a": ["second"]}


def test_skips_merge_and_tidy(tmp_path):
    make_repo(tmp_path, "a", [("Merge branch x", "2026-12-02T10:00:00+08:00"),
                              ("Tidy .gitignore", "2026-12-02T11:00:00+08:00"),
                              ("Add parser", "2026-12-02T12:00:00+08:00")])
    assert collect.changes(tmp_path, date(2026, 12, 1), lambda url: True) == {"a": ["Add parser"]}


def test_private_repo_hidden(tmp_path):
    make_repo(tmp_path, "a", [("Add parser", "2026-12-02T12:00:00+08:00")])
    assert collect.changes(tmp_path, date(2026, 12, 1), lambda url: False) == {}


def test_no_changes_prints_message(tmp_path):
    make_repo(tmp_path, "a", [("old", "2026-11-20T10:00:00+08:00")])
    assert collect.report({}) == "no changes"
    assert collect.report({"a": ["x"]}) == "## a\n- x"
