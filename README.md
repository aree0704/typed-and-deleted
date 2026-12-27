# Sorry I'm late: one line for a late reply

[![make.fun](https://make.fun/badge/u-quiet-lynx-90-1758-sorry-i-m-late-the-one-line-8da1ef72.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-sorry-i-m-late-the-one-line-8da1ef72)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-sorry-i-m-late-the-one-line-8da1ef72/aree0704/typed-and-deleted/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-sorry-i-m-late-the-one-line-8da1ef72/leaderboard)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-sorry-i-m-late-the-one-line-8da1ef72/aree0704/typed-and-deleted/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-sorry-i-m-late-the-one-line-8da1ef72)

> Sorry for the late reply, you asked if I liked your haircut, so I waited for it to grow back.

## How it was made

68 lines were written from about twenty different reasons for a late reply. They were cut to 16, and each of those was
rewritten three ways: shorter, more exact, and with another ending. The best eight were compared in pairs, in both
orders, against the contest's criteria. Those verdicts are the author's own reading; no model was asked. The two best
were then changed one word at a time. All lines, cuts and verdicts are in `NOTES.md`.

## How to run it

Python 3.13, standard library only, no network:

```
MAKEFUN_OUTPUT_DIR=out python3.13 -P -s main.py
python3.13 tests/check.py
```

`main.py` checks the line and writes it to `entry.txt` in that folder, or in `/output` when the variable is not set.
`tests/check.py` runs it twice, compares the bytes and checks the length and the number of lines.

## Licence

MIT, see `LICENSE`.
