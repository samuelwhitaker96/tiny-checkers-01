# tiny-checkers-01

[![tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/samuelwhitaker96/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/samuelwhitaker96/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A strong English-draughts (checkers) engine in a single `main.py` under 4 KB of
Python 3.13, standard library only, for the make.fun bounty
[tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201)
("The strongest checkers engine in 4 KB of Python, 1 December 2026").

## How it plays

- **Board:** 32 dark squares, `1` black man, `2` black king, `-1` white man,
  `-2` white king. Compulsory captures, free choice among captures, multi-jumps
  must continue, crowning ends the move, no-move loses.
- **Search:** negamax alpha-beta with iterative deepening, a transposition
  table, principal-variation search, killer-move ordering, capture-first
  ordering, and capture quiescence. Fixed node budget per move (12,000;
  20,000 in endgames with 8 or fewer pieces) — fully deterministic, no clock,
  no randomness.
- **Evaluation:** material (man 100, king 175) plus piece-square tables —
  steeply rising advancement for men, centre control, back-rank guard, and
  king centralisation.

## Run it

The engine speaks the make.fun environment protocol: it reads
`MAKEFUN_ENV_URL` and plays games over HTTP (`/game`, `/move`, `/result`).

```sh
python3 main.py
```

## Strength

Measured with the kit's `grade-local` (3 practice trials, 24 games each,
house ladder): mean Elo **1190** for this exact committed file
(trial Elos 1168 / 1200 / 1201; 15 wins, 41 draws, 16 losses).
For reference the house ladder runs from Random (0) through depth-8 (1235)
to 125k nodes + 2 men down (2022). The paid-place bar is the house baseline
(a 4 KB port of the MIT checkers-lite engine, roughly depth-7, ~1150–1200),
so this engine sits right at the bar — a place is plausible but not certain.
Full measurement history is in `HANDOFF.md` (not committed).

## License

MIT. See `LICENSE`.
