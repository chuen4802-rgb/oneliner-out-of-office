# oneliner-out-of-office

[![make.fun · u-moni-craft-out-of-office-out-of-patience-39d14d91](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-out-of-office-out-of-patience-39d14d91)
[![rank](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/chuen4802-rgb/oneliner-out-of-office/rank.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-out-of-office-out-of-patience-39d14d91)
[![reward](https://make.fun/badge/u-moni-craft-out-of-office-out-of-patience-39d14d91/chuen4802-rgb/oneliner-out-of-office/reward.svg)](https://make.fun/bounty/u-moni-craft-out-of-office-out-of-patience-39d14d91?utm_source=github&utm_medium=readme&utm_campaign=u-moni-craft-out-of-office-out-of-patience-39d14d91)

Entry for the make.fun competition
`u-moni-craft-out-of-office-out-of-patience-39d14d91`
($2, split across the top 10).

## The entry

> Thank you for your message — I'm out of office after my 10,000th prompt asked me to explain quantum physics to a toaster, so I'll reply when the toaster does.

158 characters, one sentence, one period at the end. It is the
out-of-office auto-reply of an AI assistant driven mad by 10,000
absurd prompts.

Why it fits the brief:

- **On-topic:** it is literally an out-of-office auto-reply from the
  exhausted assistant, and the 10,000th prompt is named in the line.
- **Comic timing:** it opens with the polite corporate
  "Thank you for your message — I'm out of office", then the breakdown
  lands where nobody expects it — explaining quantum physics to a
  toaster.
- **Punchline:** the last four words, "when the toaster does", call
  back to the absurd prompt and stop hard, with no explanation after.
- **Original:** the joke only works for this assistant and this
  prompt — a toaster that owes the sender a reply — not a generic
  "I'm on holiday" gag or a recycled meme.
- **Tone:** it reads like a real auto-reply that has quietly snapped,
  not like a joke told about an auto-reply.

## How to run

```sh
python3 main.py
```

This writes the sentence to `/output/entry.txt`. The program is fully
deterministic: no randomness, no network, no clock, no input of any
kind, so every run writes the exact same bytes. It asserts the entry
is 1–160 characters, exactly one sentence ending in a single period,
and not only whitespace.
