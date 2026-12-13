[![tests](https://github.com/byafnan/git-commits-to-x-posts/actions/workflows/tests.yml/badge.svg)](https://github.com/byafnan/git-commits-to-x-posts/actions/workflows/tests.yml)

# git-commits-to-x-posts

How I keep my X account ([@afnanamrdn](https://x.com/afnanamrdn)) active with a couple of posts a day about my code and dev trends, for free.

The X API now charges per post, so this skips it. Every Sunday night I look at what changed in my repos and what developers are talking about, draft next Monday to Sunday, approve it in one go, and queue the posts at Malaysia peak times with X's own scheduler. That's about ten minutes a week.

## How it works

```
my repos ──git log──▶ collect.py ──▶ drafts ──▶ I approve ──▶ X composer "Schedule" ──▶ history.md
```

1. `collect.py` lists the commits made since the last batch, across every repo in the parent folder. It skips merges and housekeeping commits, and it skips any repo that isn't public on GitHub, so nothing private leaks into a post.
2. Drafts follow [PLAYBOOK.md](PLAYBOOK.md): what to post about, the tone, the length, and the posting times.
3. Nothing gets queued until I've approved the exact text.
4. Approved posts are scheduled in the x.com web composer, which is free.
5. Each post goes into [history.md](history.md), so later posts don't repeat an angle.

Posting alone doesn't grow a new account, so twice a day there's also a short engagement round: replies to comments on my posts, replies to other developers' posts, and a few accounts worth following. Every reply and follow is approved by me first. See [Engagement](PLAYBOOK.md#engagement) for the rules.

## Example

```
$ python collect.py
## cert-stamp
- Add name reading and file naming logic
- Stamp names onto the template with pdf-lib
- Add the certificate page with live preview
- ...
- Type or paste the names when there is no Excel file

## mailroom-machine
- README: link to the live simulator
```

Fourteen cert-stamp commits became one post:

> Event certificates used to mean typing 200 names by hand. So I made cert-stamp: drop in a Canva PDF and a list of names, get one PDF per person. It runs in the browser and nothing gets uploaded. https://byafnan.github.io/cert-stamp/

## Use it

Requires Python 3.10+, git, and the [GitHub CLI](https://cli.github.com/) (`gh auth login`), which is used to check whether a repo is public.

Put this folder next to your other repos, then:

```
echo 2026-12-01 > last-batch.txt     # date of your last batch
python collect.py
```

After each batch, write the new date into `last-batch.txt`.

## Tests

```
pip install pytest
python -m pytest
```

The tests build throwaway git repos with fixed commit dates. They check the date cut-off, the housekeeping filter and the private-repo filter.

© Afnan Amirruddin. All rights reserved. Shared for viewing and learning.
