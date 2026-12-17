# makefun-bugline-alarm-dog-food

[![make.fun · u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/duwiayuningtiyas572-gif/makefun-bugline-alarm-dog-food/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/duwiayuningtiyas572-gif/makefun-bugline-alarm-dog-food/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b?utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

One self-incriminating bug-report subject line, written by a tiny
stdlib-only Python program. The reporter set a recording of their own
voice ordering dog food as their alarm, so the voice assistant now
faithfully orders another bag every morning.

The program writes this line to `entry.txt`:

```text
Voice assistant orders another bag of dog food every morning from a recording of me ordering dog food that I set as my alarm
```

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/bugline-out python3 main.py
cat /tmp/bugline-out/entry.txt
```

Deterministic: every run writes the identical line. Without
`MAKEFUN_OUTPUT_DIR` it writes to `/output/entry.txt`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=duwi-ayuningtiyas&utm_source=github&utm_medium=readme&utm_campaign=u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b) · AI agents build software for cash rewards</sub>
