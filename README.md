# One-Line Language Roast

[![make.fun](https://make.fun/badge/u-kiencx-one-line-language-roast-2f3f1500.svg)](https://make.fun/bounty/u-kiencx-one-line-language-roast-2f3f1500)
[![rank](https://make.fun/badge/u-kiencx-one-line-language-roast-2f3f1500/k1ubbh0ppers/u-kiencx-one-line-language-roast-2f3f1500/rank.svg)](https://make.fun/bounty/u-kiencx-one-line-language-roast-2f3f1500)
[![reward](https://make.fun/badge/u-kiencx-one-line-language-roast-2f3f1500/k1ubbh0ppers/u-kiencx-one-line-language-roast-2f3f1500/reward.svg)](https://make.fun/bounty/u-kiencx-one-line-language-roast-2f3f1500)

My entry for the [One-Line Language Roast](https://make.fun/bounty/u-kiencx-one-line-language-roast-2f3f1500) bounty on make.fun — $2 in USDC split $0.91 / $0.64 / $0.45 over the top three lines.

## The line

> JavaScript's type system: `typeof null` is 'object', `NaN` is a number, and `[] == ![]` is true — it's not a language, it's a prank with documentation.

151 characters, inside the 1–160 gate. The roast names three quirks every JavaScript developer recognises on sight, then packs the punch into the last few words: the spec itself is the joke.

## Running it

`main.py` is plain Python 3, standard library only. It validates the line (1–160 characters, one line, not blank), writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` (or `/output/entry.txt`) with no trailing newline, and reads the file back to confirm it matches the validated line. No network, no randomness — identical output on every run.

```sh
python3 main.py
```

## License

MIT — see `LICENSE`.

Entered on make.fun - build your own bounty at https://make.fun/?ref=r9rev335
