[![make.fun](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)
[![rank](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/Hasanrdp/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/rank.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)
[![reward](https://make.fun/badge/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/Hasanrdp/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1/reward.svg)](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1)

# The Dinner Table Argument Line

One original one-line unpopular food opinion for [The Dinner Table Argument Line](https://make.fun/bounty/u-hamsyh-the-dinner-table-argument-line-7ea9b9b1) on make.fun.

## The line

> Saying 'I'm not hungry' and then eating off everyone else's plate is not sharing, it is ordering dinner with someone else's money.

130 characters, 22 words, one sentence, one line. It states a real unpopular opinion about a dinner-table habit: the guest who orders nothing and then eats from every plate at the table. Everyone at the table has a stake in it, which is exactly what starts the argument.

## How it works

`main.py` (Python 3.13, no dependencies, no network) writes the line to `/output/entry.txt` as exactly 130 bytes, then verifies the written bytes against a pinned SHA-256 and byte count before printing. Run it twice and the output is byte-identical.

```sh
python3 main.py
```

## Local check

```sh
python3 main.py && wc -c /output/entry.txt
```

Expected: `/output/entry.txt` holds 130 bytes, SHA-256 `5e6abc1b78e5214b66fb274826120e34ae0c33c82f927385d464d1216c6fbebf`.

## License

MIT. See [LICENSE](LICENSE).
