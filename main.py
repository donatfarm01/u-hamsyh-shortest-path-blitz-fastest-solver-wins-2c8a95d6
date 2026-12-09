"""Shortest Path Blitz — fastest single-source shortest path solver.

Reads one case from /input/<id>.in and writes one answer per query to
/output/<id>.out. Directed graph, non-negative integer weights (exact
integers: answers can pass 2**53, so no floats anywhere).

Method: Dijkstra with a binary heap, run once per distinct query source,
stopping as soon as every target asked from that source is settled.
Repeated (s, t) pairs are answered once. Queries with s == t are 0.
Unreached targets are -1.
"""

import os
from heapq import heappush, heappop

INF = 1 << 62


def solve():
    in_dir = "/input"
    in_path = None
    case_id = None
    for name in os.listdir(in_dir):
        if name.endswith(".in"):
            in_path = os.path.join(in_dir, name)
            case_id = name[:-3]
            break
    with open(in_path, "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n, m, q = nums[0], nums[1], nums[2]

    adj = [[] for _ in range(n)]
    i = 3
    for _ in range(m):
        u = nums[i]
        v = nums[i + 1]
        w = nums[i + 2]
        i += 3
        adj[u].append((v, w))

    # answers[q]; None until filled. Group non-trivial queries by source,
    # then by target (repeated pairs share one computation).
    answers = [None] * q
    by_src = {}
    for qi in range(q):
        s = nums[i]
        t = nums[i + 1]
        i += 2
        if s == t:
            answers[qi] = 0
            continue
        targets = by_src.get(s)
        if targets is None:
            targets = by_src[s] = {}
        lst = targets.get(t)
        if lst is None:
            targets[t] = [qi]
        else:
            lst.append(qi)

    # Fast path: no edges at all — every non-trivial query is unreachable.
    if m == 0:
        for qi in range(q):
            if answers[qi] is None:
                answers[qi] = -1
    else:
        push = heappush
        pop = heappop
        for s, targets in by_src.items():
            if not adj[s]:
                # Source has no outgoing edge: all its targets unreachable.
                for lst in targets.values():
                    for qi in lst:
                        answers[qi] = -1
                continue
            # want[u] == 1 while u is still an unanswered target of s.
            want = bytearray(n)
            for t in targets:
                want[t] = 1
            dist = [INF] * n
            dist[s] = 0
            heap = [(0, s)]
            remaining = len(targets)
            while heap and remaining:
                d, u = pop(heap)
                if d != dist[u]:
                    continue
                if want[u]:
                    want[u] = 0
                    for qi in targets[u]:
                        answers[qi] = d
                    remaining -= 1
                    if remaining == 0:
                        break
                for v, w in adj[u]:
                    nd = d + w
                    if nd < dist[v]:
                        dist[v] = nd
                        push(heap, (nd, v))
            if remaining:
                for t, lst in targets.items():
                    if answers[lst[0]] is None:
                        for qi in lst:
                            answers[qi] = -1

    os.makedirs("/output", exist_ok=True)
    out_path = os.path.join("/output", case_id + ".out")
    with open(out_path, "w") as f:
        f.write("\n".join(str(a) for a in answers))
        f.write("\n")
    # Only ever chmod our own output file, never /output itself:
    # the grader runs as an unprivileged user on a root-owned /output
    # mount, so chmod on /output would fail EPERM and fail grading.
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    solve()
