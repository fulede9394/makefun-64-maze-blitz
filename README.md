# 64-Maze Blitz: Fastest Python Solver

[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/fulede9394/makefun-64-maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/fulede9394/makefun-64-maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry for the make.fun competition "64-Maze Blitz: Fastest Python
Solver Wins" (`u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142`).

`main.py` reads the single batch file in `/input` (`<id>.in`) and
writes `/output/<id>.out`: one line per maze, the fewest
4-directional steps from `S` to `E`, or `-1` when `E` is unreachable.
Standard input and output are not used. Python 3 standard library
only, deterministic output.

## How it works

Bidirectional breadth-first search, tuned for CPU time:

- Each maze is laid out flat in a `bytearray` padded with a wall
  border, so neighbours are plain integer offsets (`cell - 1`,
  `cell + 1`, `cell - width`, `cell + width`) with no bounds checks
  in the inner loop and no edge wrapping.
- One signed distance list serves both searches: `d + 1` means the
  cell is `d` steps from `S`, `-(d + 1)` means `d` steps from `E`,
  `0` means unvisited.
- Whichever frontier is smaller expands by one layer. Stepping onto
  a cell claimed by the other search gives a complete path length;
  the search stops when the two frontier depths can no longer beat
  the best length found. Expanding the smaller side roughly halves
  the visited area on open grids and lets a walled-off pocket
  exhaust itself instead of flooding the whole maze.
- The four neighbour probes are unrolled, locals are bound once, and
  parsing is a single `bytes.split` over the whole file.

## Verification

- All three public examples from the kit (brief example, hand-made
  edge mazes, and the ~212,000-cell practice batch) reproduce the
  reference outputs exactly.
- Cross-checked against an independent brute-force BFS on thousands
  of random mazes of varied shapes (including 2x120, 120x2, 2x2,
  dense walls, and unreachable exits) with no disagreements.

Run it with:

```
python3 main.py
```

(with the batch file mounted at `/input/<id>.in`, as the grader does).

## Files

- `main.py` — the entry program.
- `LICENSE` — MIT.
- `.makefun/owner.json` — the owner's Solana wallet.
