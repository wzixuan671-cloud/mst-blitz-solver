"""Minimum spanning tree solver.

Reads one graph from /input/<id>.in and writes the total weight of its
minimum spanning tree (or -1 when the graph is not connected) to
/output/<id>.out. When the harness sets MAKEFUN_INPUT_DIR /
MAKEFUN_OUTPUT_DIR, those directories are used instead (they are the
process driver's stand-ins for the /input and /output mounts).

Input: first line holds n (vertices) and m (edges); each of the next m
lines holds u, v and w, an undirected edge between vertices u and v
(numbered 0 to n - 1) of weight w, where 0 <= w < 2**62. n >= 1, m >= 0.
Loops and repeated edges may occur. A graph of one vertex is connected
and its answer is 0.

Method: Kruskal's algorithm. Edges are sorted by weight with the
built-in sort, then scanned once with an iterative union-find (path
halving, union by size). The scan stops as soon as n - 1 edges are
taken. All weights are exact Python integers, never floats.
"""

import os


def solve(data: bytes) -> str:
    nums = list(map(int, data.split()))
    if not nums:
        return "-1"
    n = nums[0]
    m = nums[1] if len(nums) > 1 else 0
    if m == 0:
        return "0" if n == 1 else "-1"

    # nums layout: n, m, u1, v1, w1, u2, v2, w2, ...
    edges = list(zip(nums[4::3], nums[2::3], nums[3::3]))
    edges.sort()

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        if u == v:
            continue
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == need:
                break
    return str(total) if taken == need else "-1"


def main() -> None:
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = os.listdir(in_dir)
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    ans = solve(data)
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write(ans + "\n")


if __name__ == "__main__":
    main()
