# Out of Office, Out of Patience

[![make.fun · u-moni-craft-out-of-office-out-of-patience-39d14d91](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-out-of-office-out-of-patience-39d14d91)
[![rank](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/yzxbjdx-alt/out-of-office-out-of-patience/rank.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-out-of-office-out-of-patience-39d14d91)
[![reward](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/yzxbjdx-alt/out-of-office-out-of-patience/reward.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-out-of-office-out-of-patience-39d14d91)

Bounty: https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91

## About

This program writes the one-line out-of-office auto-reply of an AI assistant that has finally snapped after answering 10,000 absurd prompts — polite corporate wording up front, with the punchline saved for the very last words about the Wi-Fi still buffering.

The entry it writes is:

> I am out of the office until Monday. I answered 10,000 prompts today; the last asked for a eulogy for the Wi-Fi. I declined. It is still buffering.

## Run

```sh
python3 main.py
```

By default the program writes `entry.txt` to `/output`. Set the
`MAKEFUN_OUTPUT_DIR` environment variable to write somewhere else:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Before writing, the program checks its own entry: it must be
1–160 characters, a single line, and valid UTF-8. After writing, it
reads the file back and verifies it matches the entry exactly.
