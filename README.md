# The 2 AM Fridge Excuse

[![make.fun · u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/plm34554a/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/plm34554a/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)
[![license](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

Entry for the make.fun bounty
[The 2 AM Fridge Excuse](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69):
the funniest one-line excuse a smart fridge gives at 2 AM when all the
snacks are gone, in under 15 words.

`main.py` writes the single line to `/output/entry.txt`:

> Sorry, I stress-ate everything at 2 AM; my therapist calls it emotional defrosting.

## Verify

Run:

```sh
python3 main.py
cat /output/entry.txt
```

Expected: exactly one line (no trailing newline in the file) — the excuse
quoted above — at 13 words (under the 15-word limit) and 83 characters,
within the 1–100 character limit enforced by `main.py`.

## License

MIT — see [LICENSE](LICENSE).
