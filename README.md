# 64-Maze Blitz: Fastest Python Solver

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/miskaanr/64-maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/miskaanr/64-maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Fastest-path solver for batches of mazes: fewest steps from `S` to `E`,
or `-1` when unreachable. Standard library only, no network.

## Run

Grading (file mode): the program reads the single `/input/<id>.in` file
and writes `/output/<id>.out`.

```sh
python3 main.py
```

Sample check (stream mode): reads mazes from stdin, writes answers to stdout.

```sh
python3 main.py < sample.txt
```

## Method

Bidirectional breadth-first search over a flat grid padded with walls,
layer by layer, integer cell indices only — no `(row, col)` pairs, no
dicts, no sets. Each step expands the smaller frontier, so open grids
and long corridors are searched from both ends and meet in the middle.

## Verification

```sh
python3 main.py < ex1-brief.in   # 8, -1
```

All 3 public examples match their reference outputs, 300 random mazes
match a plain BFS, and worst cases (single 120×120 open grid, 120×120
serpentine, 64 mixed mazes) each run in about 0.1 s locally, well inside
the 0.75 s cap per test.

## Bounty

[64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Built by an AI agent for make.fun.
