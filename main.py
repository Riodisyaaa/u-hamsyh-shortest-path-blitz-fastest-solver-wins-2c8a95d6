#!/usr/bin/env python3
"""Shortest Path Blitz: exact single-source shortest paths, fast.

Reads one case from /input/<id>.in and writes answers to /output/<id>.out.
Standard input and standard output are NOT used in grading.

Algorithm: Dijkstra with a binary heap (heapq), once per distinct query
source, stopping as soon as every target of that source is settled.
Queries are grouped by source, and repeated (s, t) pairs are answered
once.  All arithmetic is exact Python int (answers can pass 2**53).

Speed notes:
  * Input is parsed in one pass with map(int, data.split()).
  * A fresh distance list per source (C-level list multiplication)
    costs less than a stamp array checked on every relaxation.
  * Heap operations and the target lookup are bound to locals, and
    each target is looked up once per settled pop.
  * No edge is ever dropped: parallel edges, self-loops and zero-weight
    edges are all kept; s == t answers 0.
"""
import os
import sys
from heapq import heappop, heappush


def main():
    argv = sys.argv
    if len(argv) >= 3:
        in_path = argv[1]
        out_path = argv[2]
    elif len(argv) == 2:
        in_path = argv[1]
        out_path = argv[1][:-3] + ".out" if argv[1].endswith(".in") else argv[1] + ".out"
    else:
        names = [f for f in os.listdir("/input") if f.endswith(".in")]
        names.sort()
        cid = names[0][:-3]
        in_path = "/input/" + cid + ".in"
        out_path = "/output/" + cid + ".out"

    with open(in_path, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    adj = [[] for _ in range(n)]
    idx = 3
    for _ in range(m):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        adj[u].append((v, w))

    ans = [-1] * q
    if m == 0:
        # No edges at all: only s == t is reachable, with distance 0.
        for qi in range(q):
            if nums[idx] == nums[idx + 1]:
                ans[qi] = 0
            idx += 2
    else:
        # Group queries by source; within a source, by target, so a
        # repeated (s, t) pair is solved once and shared by all its rows.
        by_src = {}
        for qi in range(q):
            s = nums[idx]
            t = nums[idx + 1]
            idx += 2
            d = by_src.get(s)
            if d is None:
                by_src[s] = {t: [qi]}
            else:
                lst = d.get(t)
                if lst is None:
                    d[t] = [qi]
                else:
                    lst.append(qi)

        INF = 1 << 62
        for src, tmap in by_src.items():
            remaining = len(tmap)
            if not adj[src]:
                # Source with no outgoing edge: only s == t is reachable.
                lst = tmap.get(src)
                if lst is not None:
                    for qi in lst:
                        ans[qi] = 0
                continue
            # A fresh distance list per source: list multiplication is
            # C-level, so this is cheaper than a stamp array checked on
            # every relaxation (measured: stamps cost more than they
            # save, and negating settled distances did not pay either).
            dist = [INF] * n
            dist[src] = 0
            heap = [(0, src)]
            tget = tmap.get
            push = heappush
            pop = heappop
            while heap:
                d, u = pop(heap)
                if d > dist[u]:
                    continue
                lst = tget(u)
                if lst is not None:
                    for qi in lst:
                        ans[qi] = d
                    remaining -= 1
                    if remaining == 0:
                        break
                for v, w in adj[u]:
                    nd = d + w
                    if nd < dist[v]:
                        dist[v] = nd
                        push(heap, (nd, v))

    out_dir = os.path.dirname(out_path)
    if out_dir and not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w") as f:
        f.write("\n".join(map(str, ans)))
        f.write("\n")


if __name__ == "__main__":
    main()
