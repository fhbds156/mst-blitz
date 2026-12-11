#!/usr/bin/env python3
"""Exact minimum spanning tree solver (Kruskal) for make.fun.

Reads the single graph file from /input/<id>.in and writes the exact MST
total weight (or -1 when the graph is disconnected) to /output/<id>.out.

Input: first line n m; then m lines u v w (0-based vertices, 0 <= w < 2**62).
Loops and repeated edges are handled; weights are exact Python ints, so
totals past 2**63 are exact.

Speed notes (measured on Python 3.13, 50k vertices / 100k edges):
edges are ordered by sorting their indices with key=ws.__getitem__
(a decorated int sort) instead of sorting (weight, u, v) tuples, which
is ~30% faster overall and ~2x faster when many weights are equal;
union-find uses inlined path halving with union by size.
"""

import os

INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    names = [nm for nm in os.listdir(INPUT_DIR) if nm.endswith(".in")]
    name = names[0] if names else os.listdir(INPUT_DIR)[0]
    with open(os.path.join(INPUT_DIR, name), "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]

    if n == 1:
        ans = 0
    elif m < n - 1:
        ans = -1
    else:
        # Parallel edge arrays, sliced out of the flat parse (C-speed).
        ws = nums[4::3]
        us = nums[2::3]
        vs = nums[3::3]
        # Edge order by weight: sorting indices by key beats sorting
        # (w, u, v) tuples, and stays stable, so equal weights keep
        # input order (any order is fine: the MST total is unique).
        order = sorted(range(m), key=ws.__getitem__)

        par = list(range(n))
        sz = [1] * n
        total = 0
        taken = 0
        need = n - 1
        for i in order:
            u = us[i]
            v = vs[i]
            # find(u) with path halving, inlined
            ru = u
            while par[ru] != ru:
                par[ru] = par[par[ru]]
                ru = par[ru]
            # find(v) with path halving, inlined
            rv = v
            while par[rv] != rv:
                par[rv] = par[par[rv]]
                rv = par[rv]
            if ru != rv:
                if sz[ru] < sz[rv]:
                    ru, rv = rv, ru
                par[rv] = ru
                sz[ru] += sz[rv]
                total += ws[i]
                taken += 1
                if taken == need:
                    break
        ans = total if taken == need else -1

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    out_name = os.path.splitext(name)[0] + ".out"
    with open(os.path.join(OUTPUT_DIR, out_name), "w") as f:
        f.write(str(ans))
        f.write("\n")


if __name__ == "__main__":
    main()
