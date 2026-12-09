# BUILD-NOTES — Shortest Path Blitz: Fastest Solver Wins

## Entry

- Bounty: https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6
- Language: Python 3.13 (the bounty's one language; program is `main.py`).
  The bounty spec (RULES.txt / competition.yaml) mandates `main.py` — there is
  no TypeScript entrypoint for this bounty.
- Pot: $2, 3 paid places ($1.30 / $0.40 / $0.30). Scoring: fastest CPU time
  among entries that pass every hidden test (trimmed mean of 5 timed runs,
  net of the null-entry control).

## Approach

Dijkstra with a binary heap (`heapq`), run once per distinct query source,
stopping as soon as every target asked from that source is settled.
Repeated (s, t) pairs are answered once; s == t is 0 without a search;
a source with no outgoing edges answers -1 immediately; M == 0 answers
-1 for every non-trivial query without a search. Exact integers only
(no floats: answers can reach ~10^16, past 2^53). Input is read from
`/input/<id>.in`, answers written to `/output/<id>.out`; stdin/stdout
are not used. The program only ever chmods its own output file, never
`/output` itself.

## Verification (local, Python 3.12.3 — grader uses 3.13, stdlib only)

- Public examples, byte-exact vs kit references, 4/4:
  ex1-brief, ex2-edges, ex3-single, p1-practice — all PASS, exit 0,
  output mode 0644, identical sha256 across 3 repeated runs.
- Practice test timing (cap 1.6s): 0.187–0.194s wall, Python start included.
- Randomized self-tests: 300 random small graphs (self-loops, parallel
  edges, zero weights incl. zero cycles, unreachable targets, s == t,
  duplicate queries, weights up to 10^12) checked against an independent
  Floyd-Warshall reference — 0 failures.
- Synthetic hidden-test-shape timings (this VM, caps 1.65s unless noted):
  road-grid-like 0.170s; long chain 0.162s; wide fan-out 0.462s;
  many-sources (reach-compliant, 150 components) 0.136s;
  max-reach single source 0.324s; many ties (0/1/2 weights) 0.313s;
  repeated pairs (50,000 queries, 25 pairs) 0.309s; no-edges 0.046s
  (cap 0.6s).
- practice_floor: does not apply (applies=false in requirements), so no
  local floor benchmark exists for this bounty.

## Files

- `main.py` — the solver (written in two real edit steps: first version,
  then a performance edit adding the M == 0 / no-outgoing-edge fast paths,
  localized heap functions, and bytearray target flags).
- `LICENSE` — MIT with SPDX line.
- `README.md` — three slug-first badges + bounty link (verbatim from
  requirements `how_to_submit.readme_template`).
- `.makefun/owner.json` — primary wallet
  7jLWGsBEN9wE9BhzRdr4yb5NVyhheZCLMdfpKara5EcD.
