# tiny-checkers-engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/wangdechi/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/wangdechi/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A 4 KB Python checkers engine for [make.fun](https://make.fun)'s "The strongest checkers engine in 4 KB of Python" bounty. Negamax alpha-beta with iterative deepening, transposition table, history heuristic and quiescence search, on a fixed budget of 25,000 nodes per move: deterministic, no clock, no randomness. Practice Elo 1120 (trial-0) / 1034 (trial-1) on the kit gauntlet.

## Run

The engine plays through the make.fun environment over HTTP:

```
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 -P -s main.py
```

## Files

- `main.py` — the whole engine, 4,000 bytes, Python 3.13, standard library only
- `LICENSE` — MIT
