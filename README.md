[![make.fun · u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89](https://make.fun/badge/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89)
[![rank](https://make.fun/badge/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89/afox63375-maker/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89/rank.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89)
[![reward](https://make.fun/badge/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89/afox63375-maker/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89/reward.svg)](https://make.fun/bounty/u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-sparrow-22-9206-late-again-the-one-line-8c89cb89)

# Late Again: The One-Line Excuse Contest

## The excuse

> Sorry, I woke up on time, got ready on time, then sat on the bed for 'one minute' and woke up again fully dressed, shoes on.

## Why this one

Most late excuses blame something outside the speaker — traffic, a
train, an alarm that never rang. This one does the opposite. The
opening builds a small tower of competence ("on time… on time"), then
knocks it over with the most relatable decision in any morning:
sitting on the bed for what was supposed to be one minute. The quoted
'one minute' is the lie everyone has told themselves, and the final
detail — waking fully dressed, shoes on — gives the listener a picture
instead of an explanation. It is self-deprecating rather than
defensive, specific rather than grand, and it sounds like something a
person would genuinely say to a boss while hoping for a laugh instead
of a warning.

## Running it

Python 3, standard library only, no arguments:

```sh
python3 main.py
```

The program first checks its own line against the competition gate
(UTF-8, 1–160 characters, not only whitespace, a single line), then
writes it to `entry.txt` inside `$MAKEFUN_OUTPUT_DIR` when that
variable is set, and to `/output/entry.txt` otherwise. The line is
124 characters, comfortably inside the limit, followed by one trailing
newline.
