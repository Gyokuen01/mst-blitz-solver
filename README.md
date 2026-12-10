# Minimum Spanning Tree Blitz — Fastest Exact Solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Gyokuen01/mst-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Gyokuen01/mst-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](https://www.python.org/downloads/release/python-3.13.0/)
[![stdlib only](https://img.shields.io/badge/stdlib-only-brightgreen.svg)](https://docs.python.org/3.13/library/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Exact MST solver for the [make.fun](https://make.fun) competition
**Minimum Spanning Tree Blitz: Fastest Solver Wins**.

Reads one undirected weighted graph from `/input/<id>.in` and writes the
exact total weight of its minimum spanning tree — or `-1` when the graph
is not connected — to `/output/<id>.out`.

## Algorithm

Kruskal with union-find:

- **Exact integers only.** Weights run up to `2**62 - 1` and totals past
  `2**63` (~9.1e22), so no floats anywhere — floats lose precision above
  `2**53`.
- **Iterative find** with path halving plus union by size — no recursion,
  so a 49,800-vertex chain never hits the recursion limit.
- **Fast I/O.** The whole file is read as bytes once and parsed with
  `bytes.split` + `map(int, ...)`; the single answer is written as bytes.
- **Loops dropped at parse time** (`u == v` can never join a tree);
  repeated edges are kept and left to Kruskal.
- **Early exit** as soon as `n - 1` tree edges are taken; a shortfall
  means disconnected, so the answer is `-1` (never a forest weight).

## Usage

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

## License

MIT — see [LICENSE](LICENSE).
