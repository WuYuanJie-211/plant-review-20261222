# Your Houseplant Writes Your Performance Review

[![make.fun](https://make.fun/badge/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f/WuYuanJie-211/plant-review-20261222/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f/WuYuanJie-211/plant-review-20261222/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-houseplant-writes-your-8bce241f)

A calathea delivers its annual review of its human: misting passes,
watering fails, and tap water has earned the human a 30-day PIP.

## How to run

```bash
python3 main.py
```

This creates `/output` if needed, writes the one-line review to
`/output/entry.txt` with mode 0644, and exits 0. Python 3 standard
library only; no dependencies, and nothing is written back into
this repository.

## Output contract

`/output/entry.txt` contains exactly one line — the 144-character
review — followed by a single trailing newline (145 bytes total,
UTF-8, mode 0644):

> Annual review: meets expectations on misting, fails on watering; my calathea leaves are crisping from your tap water, so you're on a 30-day PIP.

Before writing, `main.py` validates the text: 1-200 characters,
single line, no leading/trailing whitespace, no control
characters. The write is atomic (temp file in `/output`, chmod
0644, rename over the target, with a direct-write fallback), so a
reader never sees a partial file.

## Verification

Verified locally and as uid 65534 against a read-only copy of this
repo with a fresh `/output`: exit 0, mode 0644, 145 bytes,
sha256 `6da360fd61770e5d764d92fb4f274f7745ea511da2e835223cd0167e4a018172`.
The validator's rejection paths (empty, over 200 chars, padded,
multi-line) are covered by direct calls to `validate_review`.
