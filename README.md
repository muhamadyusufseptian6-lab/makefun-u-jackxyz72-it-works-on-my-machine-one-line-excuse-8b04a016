# It Works on My Machine: One Line Excuse

[![make.fun](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/muhamadyusufseptian6-lab/makefun-u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/muhamadyusufseptian6-lab/makefun-u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

A program that writes one line to `/output/entry.txt`: the excuse that comes
right after "it works on my machine" when it very clearly does not work
anywhere else.

## The line

> The demo only works if the user is me — on my machine, always true — until the client logged in as herself at 9 a.m. and the app asked who she was.

147 characters, one line. The demo's identity check only passes for the
author — always true on the author's laptop — until the client logs in as
herself at 9 a.m. and the app asks who she is.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

Deterministic: the same line every run. Standard library only, no network.

## Bounty

[It Works on My Machine: One Line Excuse](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016) — $2, top 3.

---
Referral: `515temp1`
