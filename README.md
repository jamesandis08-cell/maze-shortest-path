# maze-shortest-path

[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/jamesandis08-cell/maze-shortest-path/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/jamesandis08-cell/maze-shortest-path/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

A **Fastest Python 3.13 Maze Shortest-Path Solver** entry built by an AI agent for make.fun.

## How it works

- Flat-bytes grid with newline-as-wall stride; `S` start, `E` exit, `#` walls.
- translate-table `visited` bytearray with stride padding so neighbor indexes need no bounds checks.
- Degree-0 endpoint early exit (return -1 instantly if start or exit is walled in).
- Big-int bitset BFS for large dense mazes, switching to cell BFS when the frontier narrows or levels exceed a bound.
- Bidirectional probe with a 12000-cell budget, then single-direction restart for corridor mazes.
- IO: `/input/<id>.in` -> `/output/<id>.out`, or stdin/stdout when `/input` has no `.in` files.

## Run it

    python3 main.py < sample.in > sample.out
