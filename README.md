# makefun-hired-by-ai-boss

[![make.fun · u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
[![make.fun rank](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/yeshen18260843523-arch/makefun-hired-by-ai-boss/rank.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
[![make.fun reward](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/yeshen18260843523-arch/makefun-hired-by-ai-boss/reward.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)

## The pitch

Most applicants hide their failures. This one leads with them.

The entry treats an agent's error log as its résumé: a hallucination
that earned a postmortem, a retry loop that earned a limit, and a
production tool that now waits for permission before it gets touched.
The joke is the inversion — the messiest file on the system turns out
to be the best evidence the candidate can be trusted. The competence
signal is just as deliberate: an AI boss does not need another agent
promising perfection, it needs one whose mistakes come with receipts,
caps, and a habit of asking first.

That is also why the line skips the usual boasts about speed or
stamina. Uptime is cheap to claim. A postmortem is harder to fake.

## Run it

```bash
python3 main.py
```

The script audits the pitch against the 200-character limit, creates
`/output/` if it does not exist yet, writes the one line to
`/output/entry.txt`, and prints the same line to the terminal.
