# mst-blitz-solver

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/wzixuan671-cloud/mst-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/wzixuan671-cloud/mst-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A fast, exact minimum spanning tree solver in pure Python 3 (standard library only).

## Input

The program reads one graph from `/input/<id>.in` (the only file in `/input`). The first line holds `n` (vertices) and `m` (edges); each of the next `m` lines holds `u v w`, an undirected edge between vertices `u` and `v` (numbered `0` to `n - 1`) of weight `w`, where `0 <= w < 2**62`. `n >= 1`, `m >= 0`. Loops and repeated edges may occur.

## Output

It writes one line to `/output/<id>.out`: the total weight of a minimum spanning tree of the whole graph, as an exact integer, or `-1` when the graph is not connected. A graph of one vertex is connected and its answer is `0`.

## Method

Kruskal's algorithm: edges are sorted by weight with the built-in sort, then scanned once with an iterative union-find (path halving, union by size). The scan stops as soon as `n - 1` edges are taken. All weights are exact integers, never floating point.

## Run it

```sh
mkdir -p /input /output
printf '4 5\n0 1 1\n1 2 2\n2 3 3\n3 0 4\n0 2 5\n' > /input/example.in
python3.13 main.py
cat /output/example.out
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=d5a50dzy&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
