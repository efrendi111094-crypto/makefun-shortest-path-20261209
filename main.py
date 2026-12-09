"""Shortest Path Blitz: fastest deterministic solver.

Reads one weighted directed-graph case from /input/<id>.in (the only
file in /input) and writes one shortest-distance answer per query
line to /output/<id>.out: the distance, or -1 when unreachable.

Method: Dijkstra with a binary heap (heapq), once per distinct query
source, with three speed measures that matter on the hidden tests:

* queries are grouped by source, and identical (source, target)
  pairs are answered once;
* each run stops as soon as every target asked from that source is
  settled (a popped node is final in Dijkstra order);
* distances use a stamp array instead of a fresh N-entry list per
  source, so many-source tests pay no O(N) setup per source.

Weights are non-negative integers (0 allowed, so zero-weight cycles
are fine); parallel edges and self-loops are kept as given; s == t
answers 0. Pure standard library, deterministic, no network.

Local testing: with no file in /input it reads the case from stdin
and prints the answers to stdout (the kit's sample-check form).
"""

import os
import sys
from heapq import heappop, heappush


def solve(data):
    """Return the answer lines for one case given as raw bytes."""
    nums = list(map(int, data.split()))
    if not nums:
        return []
    pos = 0
    n = nums[pos]
    m = nums[pos + 1]
    q = nums[pos + 2]
    pos += 3
    if n < 0 or m < 0 or q < 0:
        raise ValueError("negative graph size")
    if len(nums) < 3 + 3 * m + 2 * q:
        raise ValueError("truncated case: fewer numbers than declared")
    if n == 0:
        return ["-1"] * q

    # Adjacency: list per node of (neighbour, weight). Parallel edges
    # and self-loops are kept; Dijkstra handles both.
    adj = [[] for _ in range(n)]
    for _ in range(m):
        u = nums[pos]
        v = nums[pos + 1]
        w = nums[pos + 2]
        pos += 3
        adj[u].append((v, w))

    # Group queries by source; within a source, group by target so a
    # repeated pair is solved once.
    by_source = {}
    for qi in range(q):
        s = nums[pos]
        t = nums[pos + 1]
        pos += 2
        targets = by_source.get(s)
        if targets is None:
            by_source[s] = {t: [qi]}
        elif t in targets:
            targets[t].append(qi)
        else:
            targets[t] = [qi]

    answers = [-1] * q
    dist = [0] * n          # valid only where seen[node] == mark
    seen = [0] * n
    mark = 0
    heappush_local = heappush
    heappop_local = heappop

    for src, targets in by_source.items():
        # s == t answers 0 without any search.
        same = targets.pop(src, None)
        if same is not None:
            for qi in same:
                answers[qi] = 0
        if not targets:
            continue

        mark += 1
        dist[src] = 0
        seen[src] = mark
        heap = [(0, src)]
        remaining = len(targets)

        while heap and remaining:
            d, u = heappop_local(heap)
            # Skip stale heap entries and entries from another source.
            if seen[u] != mark or d != dist[u]:
                continue
            waiting = targets.get(u)
            if waiting is not None:
                for qi in waiting:
                    answers[qi] = d
                remaining -= 1
                if not remaining:
                    break
            du = d
            for v, w in adj[u]:
                nd = du + w
                if seen[v] != mark or nd < dist[v]:
                    seen[v] = mark
                    dist[v] = nd
                    heappush_local(heap, (nd, v))

    return [str(a) for a in answers]


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    in_files = []
    try:
        in_files = sorted(
            f for f in os.listdir(input_dir) if f.endswith(".in")
        )
    except OSError:
        in_files = []

    if in_files:
        # Grading form: read the case file, write the answer file
        # with the same id.
        name = in_files[0]
        case_id = name[:-3]
        with open(os.path.join(input_dir, name), "rb") as handle:
            data = handle.read()
        lines = solve(data)
        os.makedirs(output_dir, exist_ok=True)
        out_path = os.path.join(output_dir, case_id + ".out")
        with open(out_path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write("\n".join(lines))
            if lines:
                handle.write("\n")
    else:
        # Local sample-check form: case on stdin, answers on stdout.
        lines = solve(sys.stdin.buffer.read())
        sys.stdout.write("\n".join(lines))
        if lines:
            sys.stdout.write("\n")


if __name__ == "__main__":
    main()
