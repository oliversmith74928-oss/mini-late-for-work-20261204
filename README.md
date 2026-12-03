# Late-for-Work Excuse

One line: the funniest excuse for being late to work.

[![make.fun](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40.svg)](https://make.fun/competitions/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)
[![make.fun rank](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/oliversmith74928-oss/mini-late-for-work-20261204/rank.svg)](https://make.fun/competitions/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)
[![make.fun reward](https://make.fun/badge/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40/oliversmith74928-oss/mini-late-for-work-20261204/reward.svg)](https://make.fun/competitions/u-kreutzx-one-line-only-the-late-for-work-excuse-83242b40)

## Entry

> Sorry I'm late — my cat sat on my laptop, opened six tabs, and accidentally applied for my own job.

## How it works

`main.py` (Python 3.13 standard library only) writes that single line to `$MAKEFUN_OUTPUT_DIR/entry.txt`. It never writes into the repository directory at run time, and two runs produce byte-identical output.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
