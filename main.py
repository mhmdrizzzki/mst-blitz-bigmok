#!/usr/bin/env python3
"""Minimum Spanning Tree Blitz: exact MST total, fastest.

Reads /input/<id>.in, writes /output/<id>.out. Kruskal: sort the edges once with
the C-level sort, then union-find with halving and union by size, stopping as soon
as n-1 edges are in. Disconnected -> -1; a lone vertex -> 0.
"""
import os


def main() -> None:
    src = os.environ.get("INPUT_DIR") or "/input"
    dst = os.environ.get("OUTPUT_DIR") or "/output"
    name = sorted(os.listdir(src))[0]
    cid = name[:-3] if name.endswith(".in") else name
    nums = list(map(int, open(os.path.join(src, name), "rb").read().split()))
    n = nums[0]
    m = nums[1]
    if m:
        edges = sorted(zip(nums[4::3], nums[2::3], nums[3::3]))
    else:
        edges = []
    par = list(range(n))
    sz = [1] * n
    total = 0
    need = n - 1
    for w, u, v in edges:
        if u == v:
            continue
        ru = u
        while par[ru] != ru:
            par[ru] = par[par[ru]]
            ru = par[ru]
        rv = v
        while par[rv] != rv:
            par[rv] = par[par[rv]]
            rv = par[rv]
        if ru != rv:
            if sz[ru] < sz[rv]:
                ru, rv = rv, ru
            par[rv] = ru
            sz[ru] += sz[rv]
            total += w
            need -= 1
            if not need:
                break
    ans = 0 if n <= 1 else (total if need == 0 else -1)
    os.makedirs(dst, exist_ok=True)
    with open(os.path.join(dst, cid + ".out"), "w") as fh:
        fh.write("%d\n" % ans)


if __name__ == "__main__":
    main()
