"""Minimum Spanning Tree Blitz: fastest exact MST solver.

Reads one undirected weighted graph from /input/<id>.in (the only file
in /input) and writes the exact total weight of its minimum spanning
tree, or -1 when the graph is not connected, to /output/<id>.out.

Algorithm: Kruskal with union-find (path halving + union by size),
iterative find, exact Python integers throughout (weights up to
2**62 - 1, totals up to ~9.1e22, far past 2**63 -- never floats).
Input is parsed in one C-level pass (bytes.split + map(int, ...)).
Loops (u == v) are dropped while parsing: no spanning tree uses one.
"""

import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def main():
    names = os.listdir(INPUT_DIR)
    name = names[0]
    with open(INPUT_DIR + "/" + name, "rb") as f:
        data = f.read()

    nums = map(int, data.split())
    it = iter(nums)
    n = next(it)
    m = next(it)
    # Edges as (weight, u, v) so a plain tuple sort orders by weight.
    # Loops are skipped here; repeated edges are kept (Kruskal decides).
    edges = [(w, u, v) for u, v, w in zip(it, it, it) if u != v]

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1

    edges.sort()
    for w, u, v in edges:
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

    if taken != need:
        total = -1

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(OUTPUT_DIR + "/" + out_name, "wb") as f:
        f.write(str(total).encode("ascii") + b"\n")


if __name__ == "__main__":
    main()
