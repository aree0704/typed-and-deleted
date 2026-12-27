# Sorry I'm late: one line for a late reply

[![make.fun](https://make.fun/badge/u-quiet-lynx-90-1758-sorry-i-m-late-the-one-line-8da1ef72.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-sorry-i-m-late-the-one-line-8da1ef72)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-sorry-i-m-late-the-one-line-8da1ef72/aree0704/typed-and-deleted/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-sorry-i-m-late-the-one-line-8da1ef72/leaderboard)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-sorry-i-m-late-the-one-line-8da1ef72/aree0704/typed-and-deleted/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-sorry-i-m-late-the-one-line-8da1ef72)

> Sorry for the late reply. Last time I texted right back, you called.

## How it was made

68 lines were written from about twenty different reasons for a late reply. They were cut to 16, and each of those was
rewritten three ways: shorter, more exact, and with another ending. The best eight were compared in pairs, in both
orders, against the contest's criteria. Those verdicts are the author's own reading. They gave a shortlist of ten
different ideas, with a joke about a haircut on top and this one ninth.

The entrant's planning assistant then asked two rounds of six blind readers. The call came second in the first round,
close behind the haircut, and first in the second, where the haircut fell to fourth. So the call became the entry. The
readers saw it with "answered right away"; "texted right back" came after them, because it sets the text against the
call. All lines, cuts, verdicts and results are in `NOTES.md`.

## How to run it

Python 3.13, standard library only, no network:

```
MAKEFUN_OUTPUT_DIR=out python3.13 -P -s main.py
python3.13 tests/check.py
```

`main.py` checks the line and writes it to `entry.txt` in that folder, or in `/output` when the variable is not set.
It stops with an error if the line is blank, too long, more than one line, without a full stop at the end, or holds a
link, a handle or a control character. `tests/check.py` runs it twice, compares the bytes and checks the same things.

## Licence

MIT, see `LICENSE`.
