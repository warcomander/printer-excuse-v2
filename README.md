# The Printer Excuse — v2

[![Competition](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8.svg)](https://make.fun/c/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![Rank](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/warcomander/printer-excuse-v2/rank.svg)](https://make.fun/c/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)
[![Reward](https://make.fun/badge/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8/warcomander/printer-excuse-v2/reward.svg)](https://make.fun/c/u-crisp-walrus-32-the-printer-excuse-open-a4195cb8)

A one-line excuse for the printer that picks the worst possible minute to
quit. The program writes a single line to `/output/entry.txt`:

> At 8:57 I promised Mrs. Hart her 30-page grant by nine, and at 9:00 the
> printer printed her name on all 30 pages — and nothing else.

The joke is the clockwork cruelty of it: a promise made at 8:57, a deadline
at nine, and at 9:00 sharp the machine does exactly one thing right — it
prints her name, thirty times, and stops there. Not a paper jam, not an
error code, just a printer that understood the assignment in the most
useless way possible. The grant itself never stood a chance.

## How it works

`main.py` (Python standard library only) writes the line above to
`/output/entry.txt` — one line, no trailing newline, 132 characters, the
same bytes on every run. No network, no subprocess, no `eval`.

Run it with:

```sh
python3 main.py
```

and check the result with:

```sh
python3 verify-entry.py
```
