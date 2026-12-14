#!/usr/bin/env python3
"""Exact minimum vertex cover sizes, pure Python, least CPU wins.

Input (stdin, or /input/<id>.in files when the harness provides them):
line 1 is T, then T graphs, each 'N M' followed by M lines 'u v'.
Output: one integer per graph -- the size of a minimum vertex cover.

Method: minimum vertex cover = N - maximum independent set, and a maximum
independent set is a maximum clique in the complement graph. The graph is
split into connected components first (isolated vertices cost nothing,
each component is solved on its own), then each component's complement
clique is found with a bitmask branch-and-bound using greedy coloring
bounds (Tomita-style), seeded by a greedy clique. N <= 40, so vertex sets
fit in Python ints and every set operation is a single bigint op.
"""

import os
import sys


def max_clique_size(adj, n):
    """Size of a maximum clique. adj[i] is a bitmask of i's neighbours."""
    # Greedy clique seed, trying vertices in decreasing degree order.
    order = sorted(range(n), key=lambda i: -adj[i].bit_count())
    best = 0
    for start in order[: min(n, 8)]:
        size = 1
        cand = adj[start]
        while cand:
            lsb = cand & -cand
            v = lsb.bit_length() - 1
            size += 1
            cand &= adj[v]
        if size > best:
            best = size
    if best == n:
        return best

    # Branch and bound with greedy coloring of the candidate set.
    # Vertices are coloured in order; colour number bounds any clique
    # inside the prefix, so branches that cannot beat `best` are cut.
    def expand(cand, depth):
        nonlocal best
        # Colour-sort candidates: returns (vertices, colour bounds).
        verts = []
        bounds = []
        uncoloured = cand
        colour = 0
        while uncoloured:
            colour += 1
            avail = uncoloured
            while avail:
                lsb = avail & -avail
                v = lsb.bit_length() - 1
                verts.append(v)
                bounds.append(colour)
                uncoloured &= ~lsb
                avail &= ~lsb & ~adj[v]
        for i in range(len(verts) - 1, -1, -1):
            if depth + bounds[i] <= best:
                return
            v = verts[i]
            new_cand = cand & adj[v]
            if new_cand:
                expand(new_cand, depth + 1)
            elif depth + 1 > best:
                best = depth + 1
            cand &= ~(1 << v)

    expand((1 << n) - 1, 0)
    return best


def min_vertex_cover(n, edges):
    if n == 0 or not edges:
        return 0
    adj = [0] * n
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    # Split into connected components; isolated vertices are free.
    seen = 0
    total = 0
    for s in range(n):
        if adj[s] == 0 or (seen >> s) & 1:
            continue
        comp = []
        stack = [s]
        seen |= 1 << s
        while stack:
            x = stack.pop()
            comp.append(x)
            nbrs = adj[x] & ~seen
            while nbrs:
                lsb = nbrs & -nbrs
                seen |= lsb
                stack.append(lsb.bit_length() - 1)
                nbrs &= nbrs - 1
        k = len(comp)
        if k == 1:
            continue
        index = {v: i for i, v in enumerate(comp)}
        # Complement adjacency inside the component (no self-loops).
        full = (1 << k) - 1
        comp_adj = []
        for v in comp:
            mask = 0
            nbrs = adj[v]
            while nbrs:
                lsb = nbrs & -nbrs
                mask |= 1 << index[lsb.bit_length() - 1]
                nbrs &= nbrs - 1
            comp_adj.append(full & ~mask & ~(1 << index[v]))
        total += k - max_clique_size(comp_adj, k)
    return total


def solve_text(text):
    data = list(map(int, text.split()))
    if not data:
        return ""
    t = data[0]
    pos = 1
    out = []
    for _ in range(t):
        if pos + 1 >= len(data):
            break
        n, m = data[pos], data[pos + 1]
        pos += 2
        edges = []
        for _ in range(m):
            if pos + 1 >= len(data):
                break
            u, v = data[pos], data[pos + 1]
            pos += 2
            if u != v and 0 <= u < n and 0 <= v < n:
                edges.append((u, v))
        out.append(str(min_vertex_cover(n, edges)))
    return "\n".join(out) + ("\n" if out else "")


def main():
    # Harness mode: /input/<id>.in -> /output/<id>.out, one case per file.
    if os.path.isdir("/input"):
        names = sorted(f for f in os.listdir("/input") if f.endswith(".in"))
        if names:
            os.makedirs("/output", exist_ok=True)
            for name in names:
                with open(os.path.join("/input", name), encoding="utf-8") as f:
                    result = solve_text(f.read())
                with open(os.path.join("/output", name[:-3] + ".out"), "w", encoding="utf-8") as f:
                    f.write(result)
            return
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8") as f:
            sys.stdout.write(solve_text(f.read()))
        return
    sys.stdout.write(solve_text(sys.stdin.read()))


if __name__ == "__main__":
    main()
