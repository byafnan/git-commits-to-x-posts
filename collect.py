"""List commits made since the last X batch, in repos that are public on GitHub.

Usage: python collect.py            (reads last-batch.txt next to this file)
"""
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).parent
SKIP = re.compile(r"^(Merge|Tidy|Update links)\b")  # housekeeping, nothing to post about


def git(repo, *args):
    r = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, encoding="utf8")
    return r.stdout.strip() if r.returncode == 0 else ""


def is_public(url):
    slug = re.sub(r"^https://github\.com/|\.git$", "", url)
    r = subprocess.run(["gh", "repo", "view", slug, "--json", "visibility", "-q", ".visibility"],
                       capture_output=True, text=True)
    return r.stdout.strip() == "PUBLIC"


def changes(root, since, is_public=is_public):
    out = {}
    for repo in sorted(p for p in Path(root).iterdir() if (p / ".git").is_dir()):
        url = git(repo, "remote", "get-url", "origin")
        if not url.startswith("https://github.com/"):
            continue
        # Commit date, so backdated history before `since` stays out.
        log = git(repo, "log", "--no-merges", f"--since={since.isoformat()}T00:00:00", "--format=%s", "--reverse")
        subjects = [s for s in log.splitlines() if s and not SKIP.match(s)]
        if subjects and is_public(url):
            out[repo.name] = subjects
    return out


def report(found):
    if not found:
        return "no changes"
    return "\n\n".join(f"## {name}\n" + "\n".join(f"- {s}" for s in subjects) for name, subjects in found.items())


if __name__ == "__main__":
    since = date.fromisoformat((HERE / "last-batch.txt").read_text().strip())
    sys.stdout.reconfigure(encoding="utf8")
    print(report(changes(HERE.parent, since)))
