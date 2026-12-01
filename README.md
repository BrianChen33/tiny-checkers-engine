[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/BrianChen33/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/BrianChen33/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# tiny-checkers

A checkers engine in a single 4,096-byte Python file (`main.py`), written
from scratch for the make.fun competition
`tiny-checkers-01-run-20261201`.

It plays English draughts (OpenSpiel dialect) against the house ladder
through the env at `MAKEFUN_ENV_URL`, one game after another until the
trial ends.

## How it plays

- 32-bit bitboards (one int per side plus a kings mask), move generation
  by per-piece jump DFS (compulsory captures, multi-jumps, crowning
  stops the move).
- Fail-soft negamax alpha-beta with a transposition table (65,536
  entries, cleared per game), iterative deepening to depth 12, and a
  fixed node budget per move (12,000 nodes) — never a clock, never
  randomness, never a model call, so a replay reproduces every move.
- Forced-capture quiescence: at depth 0 the search continues through
  every capture instead of returning a static score.
- Evaluation (from the side to move): man 100, king 175/190/210 by
  piece count, man advance, centre, back-rank, mobility, and a trade
  term that grows as pieces come off. Win/loss ±30000, draw 0.

## Files

- `main.py` — the whole engine (standard library only).
- `LICENSE` — MIT.
