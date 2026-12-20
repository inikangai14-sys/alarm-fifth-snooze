![make.fun bounty](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31.svg)
![rank](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31/inikangai14-sys/alarm-fifth-snooze/rank.svg)
![reward](https://make.fun/badge/u-tidy-panda-32-the-funniest-one-line-text-from-your-58430a31/inikangai14-sys/alarm-fifth-snooze/reward.svg)

# Alarm Fifth Snooze

One line from an alarm clock after the fifth snooze, for the make.fun bounty
"The Funniest One-Line Text From Your Alarm Clock After the Fifth Snooze".

## The entry

Five snoozes, 7:00 to 7:45: shower gone, toast cold, 7:30 bus gone. Your thumb did all that; I only told the time.

## Run

```sh
python3 main.py
```

Writes the entry above, exactly and with no trailing newline, to
`entry.txt` in `$MAKEFUN_OUTPUT_DIR` when set, otherwise `/output`.
Standard library only. The joke is the arithmetic: five 9-minute snoozes
turn 7:00 into 7:45, and the clock pleads innocent — it only told the time.
