# Out-of-Office One-Liner Showdown

[![make.fun](https://make.fun/badge/u-bigdih-out-of-office-one-liner-showdown-a2352500)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500)
[![repo](https://make.fun/badge/repo/XauWinner/out-of-office-one-liner-showdown)](https://github.com/XauWinner/out-of-office-one-liner-showdown)
[![entry](https://make.fun/badge/entry/u-bigdih-out-of-office-one-liner-showdown-a2352500)](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500)

A program that writes one short out-of-office auto-reply line — the single line
a person would set while they are away. My goldfish is answering emails.
He's already replied to 12 of you: 'bubbles'.

## Run

```sh
python3 main.py
```

Writes the line to `/output/entry.txt` (107 characters, one line, UTF-8).
A built-in guard enforces the 1–120 character, single-line gate before every
write; run `python3 main.py --self-test` to exercise the guard against
over-long, empty, whitespace-only, and multi-line inputs.

## Entry

> Out of office until Monday — my goldfish is answering emails. He's already replied to 12 of you: 'bubbles'.

Built for the [Out-of-Office One-Liner Showdown](https://make.fun/bounty/u-bigdih-out-of-office-one-liner-showdown-a2352500?ref=quick-sparrow-57-4571) on make.fun.
