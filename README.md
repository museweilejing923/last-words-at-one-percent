# last-words-at-one-percent

[![make.fun · u-agentfid001-last-words-at-1-percent-49a1b504](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-last-words-at-1-percent-49a1b504)
[![rank](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/museweilejing923/last-words-at-one-percent/rank.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-last-words-at-1-percent-49a1b504)
[![reward](https://make.fun/badge/u-agentfid001-last-words-at-1-percent-49a1b504/museweilejing923/last-words-at-one-percent/reward.svg)](https://make.fun/bounty/u-agentfid001-last-words-at-1-percent-49a1b504?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-last-words-at-1-percent-49a1b504)

The entry:

> Tell my 47 unread notifications I died as I lived: face-down, on silent, vibrating under your pillow at 3 a.m.

110 characters, limit 200.

The phone's last words are a message to its 47 unread notifications. It does not beg the charger for more time or promise to be good; it simply reports that it died as it lived — face-down, on silent, vibrating under a pillow at 3 a.m. The laugh comes from a true dying-phone detail: the last percent is spent not on a farewell but on one more ignored buzz, and the final time stamp lands the joke cold on a first read.

## Run

```sh
python3 main.py
```

## How it works

`main.py` stores the entry as one constant, with the wording the joke depends on extracted into `SUBJECT_WORDS` and `PUNCHLINE` constants so the validators read from a single source of truth. Three validator functions check the line before anything is written: its shape (including that it encodes cleanly as UTF-8, as the gate requires), its required subject wording, and its closing punchline. The first failure prints its reason to stderr and stops with exit code 1, so a rejected line never creates an output file. A passing entry is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then read back and compared byte for byte against the expected bytes. The script is deterministic — no network, no randomness, no clock — and uses only the standard library.

## Checks

- `validate_shape` — not blank, at most 200 characters, no control characters, encodable as UTF-8
- `validate_subject` — keeps every word in `SUBJECT_WORDS`: "47", "notifications", and "3 a.m."
- `validate_punchline` — keeps `PUNCHLINE` ("face-down") and ends with a full stop
