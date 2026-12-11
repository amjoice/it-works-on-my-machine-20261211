# it-works-on-my-machine-20261211

[![make.fun · bounty](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![make.fun · rank](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/amjoice/it-works-on-my-machine-20261211/rank.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)
[![make.fun · reward](https://make.fun/badge/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016/amjoice/it-works-on-my-machine-20261211/reward.svg)](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016)

Entry for the [It Works on My Machine: One Line Excuse](https://make.fun/bounty/u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016) bounty on [make.fun](https://make.fun).

## What it does

`main.py` (stdlib only) writes one line — the excuse right after
"it works on my machine" — to `/output/entry.txt`:

> Because my laptop still points the API, via a 2022 hosts-file entry, at the mini-PC under my desk — which died at 3:07 a.m., paged you, and left me asleep.

A specific confession rather than a generic bug joke: it names the
exact thing that differed (a 2022 hosts-file entry pointing at a
mini-PC under the desk), the exact hour it broke (3:07 a.m.), and
the exact person harmed (the on-call engineer who got paged, while
the author stayed asleep).

## Run

```sh
python3 main.py
```

It writes `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), mode 0644.
