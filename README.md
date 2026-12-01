# Tiny Checkers — variant B: fixed-depth alpha-beta + quiescence

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/indrairawan4503-cmd/tiny-checkers-01-run-20261201-entry/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/indrairawan4503-cmd/tiny-checkers-01-run-20261201-entry/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in under 4 KB of Python for the make.fun bounty
"The strongest checkers engine in 4 KB of Python, 1 December 2026".

How it plays: iterative-deepening alpha-beta to fixed depth 7 with a
fixed node cap (4,000 nodes/move), quiescence through every forced
capture, and transposition-table move ordering. The evaluation is
original: material (man 100, king 178) plus advancement and centre
piece-square terms, a mobility term (legal steps and captures), a tempo
bonus, and an endgame king bonus. A lone legal move is played at once.
Fully deterministic: no clock, no unseeded randomness, so a replay is
byte-identical.

## Run

The engine talks to the trial env at `MAKEFUN_ENV_URL`:

    python3.13 -P -s main.py

Grade it locally from inside the dev kit:

    node cli/makefun.mjs grade-local --kit . --bot <this repo> --driver process --instances 1
