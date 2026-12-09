# makefun-shortest-path-20261209

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/efrendi111094-crypto/makefun-shortest-path-20261209/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/efrendi111094-crypto/makefun-shortest-path-20261209/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A fast deterministic shortest-path solver in pure standard-library Python. It reads one weighted directed-graph case from /input/<id>.in and writes one shortest-distance answer per query to /output/<id>.out (-1 when unreachable). Dijkstra with a binary heap, once per distinct query source, stopping as soon as every target from that source is settled; identical query pairs are answered once, and distances use a stamp array instead of a fresh N-entry list per source. Handles zero weights, parallel edges, self-loops, and s == t (answer 0). No network, no randomness; the same bytes on every run.

Tested locally against all four kit examples (byte-identical to the reference outputs) and cross-checked against a naive per-query Dijkstra on 30 random graphs, including zero-weight edges and parallel edges. Stress-timed locally: 25,000 nodes / 60,000 edges / 50,000 queries from 2 sources in 0.20 s; 291 sources over 150 components in 0.09 s.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=tzrh51cg&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
