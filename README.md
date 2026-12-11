# mst-blitz

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/fhbds156/mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/fhbds156/mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

An exact minimum spanning tree solver in pure Python 3.13 (stdlib only),
built for the [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
bounty "Minimum Spanning Tree Blitz: Fastest Solver Wins".

`main.py` reads one graph from `/input/<id>.in` and writes the exact MST
total weight (or `-1` when the graph is disconnected) to `/output/<id>.out`.

Input: first line `n m`; then `m` lines `u v w` (0-based vertices,
`0 <= w < 2**62`). Loops and repeated edges are handled; weights are exact
Python ints, so totals past 2**63 are exact.

How it solves each case (Kruskal):

- Parse with one `map(int, data.split())` pass, then slice out parallel
  `u`, `v`, `w` arrays.
- Order edges by sorting their indices with `key=ws.__getitem__`
  (a decorated int sort) instead of sorting `(weight, u, v)` tuples —
  measured ~30% faster overall, ~2x faster when many weights are equal.
- Union-find with inlined path halving and union by size; stops as soon
  as `n - 1` edges are taken. A graph with `m < n - 1` is answered `-1`
  without sorting.

## Run it

```sh
python3 main.py
```

Place the case file in `/input/` (e.g. `/input/f01.in`); the answer appears
in `/output/` (e.g. `/output/f01.out`).

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
