# Minimum Spanning Tree Solver

A fast, exact minimum spanning tree solver in pure Python 3 (standard
library only).

## Input

The program reads one graph from `/input/<id>.in` (the only file in
`/input`). The first line holds `n` (vertices) and `m` (edges); each of
the next `m` lines holds `u v w`, an undirected edge between vertices
`u` and `v` (numbered `0` to `n - 1`) of weight `w`, where
`0 <= w < 2**62`. `n >= 1`, `m >= 0`. Loops and repeated edges may
occur.

## Output

It writes one line to `/output/<id>.out`: the total weight of a
minimum spanning tree of the whole graph, as an exact integer, or `-1`
when the graph is not connected. A graph of one vertex is connected
and its answer is `0`.

## Method

Kruskal's algorithm: edges are sorted by weight with the built-in
sort, then scanned once with an iterative union-find (path halving,
union by size). The scan stops as soon as `n - 1` edges are taken.
All weights are exact integers, never floating point.
