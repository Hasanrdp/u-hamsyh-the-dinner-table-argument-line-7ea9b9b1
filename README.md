# The Dinner Table Argument Line

[![make.fun · u-hamsyh-the-dinner-table-argument-line-7ea9b9b1](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)
[![rank](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/Hasanrdp/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/rank.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)
[![reward](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/Hasanrdp/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/reward.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)

Entry for the make.fun bounty **The Dinner Table Argument Line**
(`u-hamsyh-the-dinner-table-argument-line-7ea9b9b1`, $2 pot, top 5 paid).
The program writes one sharp, funny sentence arguing an unpopular
food opinion — the kind of line that starts an argument over dinner.

## The line

> Saying 'I'm not hungry' and then eating off everyone else's plate is not sharing, it is ordering dinner with someone else's money.

130 bytes, UTF-8, one line, no trailing newline.

## Why this line

- **A real unpopular opinion, not a flat complaint:** it defends a
  habit everyone recognises — declaring "I'm not hungry" and then
  grazing off every plate at the table — and reframes it as a
  transaction.
- **The turn lands out loud:** "ordering dinner with someone else's
  money" is the sharp twist; the first half sets up the denial, the
  second half bills it.
- **Everyone at the table has a stake:** the dish, the sharing rule
  and the bill are all in the sentence, so anyone who has sat
  through a real argument about food feels it immediately.
- **Brevity:** one sentence, no padding — the punch is the last
  clause, and nothing after it dilutes it.

## How it runs

`main.py` (Python 3.13, standard library only, no network) holds the
line as a constant, verifies it against its pinned byte count (130)
and SHA-256 before writing, then writes it byte-for-byte to
`/output/entry.txt`. The run is deterministic: the same line, the
same bytes, every time.

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py   # local trial
```

## Files

- `main.py` — the entry program (the only entrypoint)
- `README.md` — this file
- `LICENSE` — MIT
- `.makefun/owner.json` — payout wallet for the entry
