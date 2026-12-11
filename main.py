#!/usr/bin/env python3
"""Minimum Spanning Tree Blitz: the exact total weight of a minimum spanning
tree of one graph, or -1 when it is not connected.

Reads the graph from /input/<id>.in and writes the answer to /output/<id>.out.

Kruskal, but the sort is done on one integer per edge instead of a tuple:
each edge is packed as ``w << 34 | u << 17 | v`` (vertices stay under 2^17, so
the fields never collide) and Python's C-level list sort orders the plain ints
faster than it orders tuples. The scan is an inlined union-find with path
halving and union by size, stopping the moment n-1 edges are in. Weights and
the total are Python ints, so a total past 2^63 stays exact.
"""
import os
import sys

SHIFT = 17
MASK = (1 << SHIFT) - 1  # 131071, above the 50000-vertex cap


def solve(nums):
    n = nums[0]
    m = nums[1]
    if n <= 1:
        return 0
    if m == 0:
        return -1
    # layout: n, m, then (u, v, w) per edge.
    weights = nums[4::3]
    left = nums[2::3]
    right = nums[3::3]
    packed = [(w << (2 * SHIFT)) | (u << SHIFT) | v
              for w, u, v in zip(weights, left, right)]
    del nums, weights, left, right
    packed.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    need = n - 1
    for key in packed:
        v = key & MASK
        u = (key >> SHIFT) & MASK
        if u == v:  # a loop joins no two components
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
            total += key >> (2 * SHIFT)
            need -= 1
            if need == 0:
                break
    return total if need == 0 else -1


def main():
    src = os.environ.get("INPUT_DIR") or "/input"
    dst = os.environ.get("OUTPUT_DIR") or "/output"
    name = sorted(os.listdir(src))[0]
    cid = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(src, name), "rb") as fh:
        nums = list(map(int, fh.read().split()))
    ans = solve(nums)
    os.makedirs(dst, exist_ok=True)
    with open(os.path.join(dst, cid + ".out"), "w") as fh:
        fh.write("%d\n" % ans)
    return 0


if __name__ == "__main__":
    sys.exit(main())
