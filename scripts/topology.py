#!/usr/bin/env python3
"""Deterministic overlay topology simulation (stdlib only).

Model, not a live network: seeded random graph, flood (BFS) relay,
partition/quorum reachability, churn. Degree anchored to pinned config
limits: peers_out range [10,1000] (Config.cpp), peers_in ceiling 1000.
Live overlay behaviour is UNTESTABLE here and labelled as such.
"""
import math, random
from collections import deque

def graph(n, deg, seed):
    rng = random.Random(seed)
    adj = {i: set() for i in range(n)}
    for i in range(n):  # ring backbone guarantees connectivity
        j = (i + 1) % n
        adj[i].add(j); adj[j].add(i)
    for i in range(n):
        while len(adj[i]) < deg:
            j = rng.randrange(n)
            if j != i:
                adj[i].add(j); adj[j].add(i)
    return adj

def flood(adj, src=0, alive=None):
    alive = alive if alive is not None else set(adj)
    seen = {src}; depth = {src: 0}; sends = 0; q = deque([src])
    while q:
        u = q.popleft()
        for v in sorted(adj[u]):
            if v not in alive:
                continue
            sends += 1
            if v not in seen:
                seen.add(v); depth[v] = depth[u] + 1; q.append(v)
    hops = [depth[v] for v in seen if v != src]
    return seen, sends, (sum(hops) / len(hops) if hops else 0.0), (max(hops) if hops else 0)

def main():
    fails = 0
    def check(name, ok, detail=""):
        nonlocal fails
        print(f"{'PASS' if ok else 'FAIL'} {name} {detail}".rstrip())
        fails += 0 if ok else 1
    for deg in (10, 20, 50):
        adj = graph(100, deg, seed=20261214)
        seen, sends, mean_hops, max_hops = flood(adj)
        dup = 1 - (len(seen) - 1) / sends if sends else 0
        print(f"topology n=100 degree>={deg} reached={len(seen)} sends={sends} "
              f"duplicate_ratio={dup:.3f} mean_hops={mean_hops:.3f} max_hops={max_hops}")
        check(f"topology.flood.deg{deg}.full_reach", len(seen) == 100)
        check(f"topology.flood.deg{deg}.dup_bounded", 0 <= dup < 1)
    adj = graph(100, 10, seed=20261214)
    # Partition: cut all edges between {0..k-1} and rest; quorum = ceil(0.67*n)
    for k in (67, 50, 33):
        alive = set(range(k))
        seen, _, _, _ = flood(adj, 0, alive)
        quorum = math.ceil(0.67 * 100)
        print(f"partition side={k} reached={len(seen)} quorum67={quorum} "
              f"quorum_reachable={len(seen) >= quorum}")
        check(f"partition.k{k}.isolated", len(seen) == k)
        check(f"partition.k{k}.quorum_verdict", (len(seen) >= quorum) == (k >= 67))
    # Churn: remove seeded fraction, flood from surviving node 0 if alive
    for pct in (10, 30, 50):
        rng = random.Random(7)
        removed = set(rng.sample(range(1, 100), pct))
        alive = set(range(100)) - removed
        seen, sends, mean_hops, _ = flood(adj, 0, alive)
        print(f"churn removed={pct} alive={len(alive)} reached={len(seen)} "
              f"reach_ratio={len(seen)/len(alive):.3f} mean_hops={mean_hops:.3f}")
        check(f"churn.p{pct}.reach_reported", 0 < len(seen) <= len(alive))
    print("UNTESTABLE live-overlay.gossip no node binary was run; relay timing/suppression unverified")
    print(f"SUMMARY topology_fail={fails}")
    return 1 if fails else 0

if __name__ == "__main__":
    raise SystemExit(main())
