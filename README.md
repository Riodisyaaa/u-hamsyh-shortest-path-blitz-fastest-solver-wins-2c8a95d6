# Shortest Path Blitz — Fastest Solver

[![Bounty](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Riodisyaaa/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Riodisyaaa/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Entry for [Shortest Path Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) — a Python 3.13 program that answers single-source shortest-path queries on large sparse directed graphs with non-negative integer weights, in the least CPU time.

## How it runs

The program reads one case from `/input/<id>.in` and writes its answers to `/output/<id>.out`. Standard input is closed and standard output is not read in grading, so the program discovers the input file by listing `/input` and derives the output name from it. (For local testing it also accepts `main.py <input.in> <output.out>`.)

Input: `N M Q`, then `M` lines `u v w` (directed edge, weight `w`), then `Q` lines `s t` (query). Output: `Q` lines, one per query in input order, each the exact minimum total weight as a decimal integer, or `-1` if `t` is unreachable from `s`.

## Algorithm

Dijkstra with a binary heap (`heapq`), once per distinct query source, stopping as soon as every target of that source is settled:

- **Queries grouped by source**, and repeated `(s, t)` pairs answered once — the 50,000-query repeated-pairs test runs only 6 searches.
- **Early stop**: a source's search ends the moment its last target is settled; nothing is explored past the last answer.
- **Exact integers throughout** — answers can pass 2^53 (up to ~10^16), so no floats anywhere; infinity is the integer `1 << 62`, far above any possible path total.
- **No edge is dropped**: parallel edges, self-loops, and zero-weight edges (including zero cycles) are all kept. `s == t` answers `0`, including when a self-loop exists.
- **Fast parsing**: the whole file is read as bytes and converted in one pass with `map(int, data.split())`.
- **Fresh distance list per source**: list multiplication is C-level, measured cheaper than a stamp array checked on every relaxation. Heap operations and the target lookup are bound to locals.
- **No-edges fast path**: when `M == 0`, answers are `0` for `s == t` and `-1` otherwise, with no search at all.

## Verification

All 4 public examples match their reference outputs byte-for-byte, and two runs of each produce byte-identical outputs:

| Example | Result | Wall time (local, Python 3.12) | Cap |
|---|---|---|---|
| ex1-brief | exact match | ~0.04 s | 1.0 s |
| ex2-edges | exact match | ~0.04 s | 1.0 s |
| ex3-single | exact match | ~0.04 s | 1.0 s |
| p1-practice (13,003 nodes, 27,207 edges, 10,000 queries) | exact match | ~0.16 s | 1.6 s |

Hand-made edge cases also pass: `s == t` with a self-loop, parallel edges with the lightest first/middle/last, zero-weight edges and zero cycles, unreachable targets (`-1`), a longer path lighter than a shorter one, a one-way edge, repeated query pairs, `M = 0`, and an exact answer of `10^16` (past 2^53) on a 10,001-node chain of `10^12` weights.

The no-argument grading path (`/input` → `/output`) was tested with bind-mounted directories and writes the correct output. Speed was benchmarked against a plain reference-style Dijkstra (fresh list per source, standard stale-entry check) on the practice test plus synthetic cases shaped like the hidden tests (many sources, many ties, zero-heavy, long chain, fan-out, road grid): this entry runs at parity with that reference (total median ratio ~1.01 across the seven cases).

## Files

- `main.py` — the solver (standard library only, no network).
- `README.md` — this file.
- `LICENSE` — MIT.
- `.makefun/owner.json` — claim file naming the payout wallet.
