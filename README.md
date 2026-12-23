# Late Again: The One-Line Excuse Contest

[![make.fun · u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89](https://make.fun/badge/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89/afox63375-maker/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89/afox63375-maker/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89)

## The excuse

> The bus was on time for once, so naturally I was the one running behind it.

## Why it works

Everyone blames the bus for being late, so this line flips the stock
excuse: the one morning transport does its job, the speaker becomes the
unreliable part of the commute. Two small honest words carry it — "for
once" admits the bus is usually late, and "naturally" admits the speaker
usually is too. The punchline, "running behind it", lands twice: literally
sprinting after the bus, and the everyday idiom for being behind schedule.
It is short enough to say out loud to a real boss, relatable to anyone who
has ever chased public transport, and every word earns its place.

## How to run

Python 3, standard library only:

```sh
python3 main.py
```

This writes the one-line excuse to `entry.txt` in `$MAKEFUN_OUTPUT_DIR`
when that variable is set, otherwise `/output/entry.txt`. Before writing,
the program self-checks the competition gate: UTF-8 text, 1–160
characters, not only whitespace, and a single line.

## Gate check

To confirm the output passes the gate by hand, run the program with
`MAKEFUN_OUTPUT_DIR` pointing at a scratch folder, then inspect the
`entry.txt` it creates: it should hold exactly one line of UTF-8 text
(75 characters for this excuse, plus a trailing newline), comfortably
inside the 1–160 character limit with no extra blank lines.
