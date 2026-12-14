# Minimum Vertex Cover: Fast Exact Graph Kernel

Exact minimum vertex cover sizes for batches of undirected graphs (T ≤ 64, N ≤ 40), pure Python standard library, least CPU wins.

[![make.fun](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)
[![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/viseweb3/vertex-cover-makefun-20261214/rank.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/viseweb3/vertex-cover-makefun-20261214/reward.svg)](https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd)

## Approach

Minimum vertex cover = N − maximum independent set, and a maximum independent set is a maximum clique in the complement graph. Each graph is first split into connected components (isolated vertices cost nothing), then each component's complement clique is solved exactly with a bitmask branch-and-bound: greedy coloring bounds (Tomita-style) prune any branch that cannot beat the incumbent, and a greedy clique seeds the lower bound. With N ≤ 40 every vertex set fits in a Python int, so set operations are single bigint ops and the search stays tiny even on dense or empty extremes.

## Run

```bash
python3 main.py < sample.txt
```

Reads T then T graphs (`N M` followed by M `u v` lines) and prints one exact minimum cover size per line. When the harness provides `/input/<id>.in` files instead, each is answered to `/output/<id>.out`.
