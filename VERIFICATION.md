# Verification

Rerun results for every experiment. Each rerunnable experiment was rerun on a copy, and its output compared with the results in this repository.

| Experiment | Rerun |
|---|---|
| 01 subset-sum door law | identical S and effort in all 230 cases (time fields differ) |
| 02 subset-sum door | identical S and effort in all 160 cases (time fields differ) |
| 03 two directions | identical case counts (time fields differ) |
| 04 river rule | results.csv and results.json byte-identical |
| 05 river nominations | results.json identical |
| 08 question distance | results.csv and results.json byte-identical |
| 06 SAT on real solvers | not rerun here: needs python-sat (Minisat22, Cadical153); numbers as reported, cross-solver checked in its report |
| 07 P vs NP lab session | archival reading, no script |

Python 3.12.3; standard library, plus numpy 1.26.4 in experiments 01 and 03.
| 09 door constant | results.csv and results.json identical on rerun |
| 10 door constant II | results.csv and results.json byte-identical on rerun |
| 11 door constant III | results.csv and results.json byte-identical on rerun |
| 12 circle 2 Poisson at the door | results.csv and results.json identical on rerun |
| 13 circle 4 question distance, joint probability | results.csv and results.json identical on rerun |
| 14 circle 5 river, premium d | results.csv and results.json identical on rerun |
| 15 circle 5b river, capacity L | results.csv and results.json identical on rerun |
| 16 circle 3 effort | results.csv and results.json byte-identical on rerun |
| 17 circle 6 SAT door law | results.csv and results.json identical on rerun |
| 18 circle 6b SAT median | S identical in all 4000 cases on rerun |
| 19 circle 7 candidate algorithm | results.csv and results.json identical on rerun |
| measurements paper | archival: every number is from experiments 01 and 09–19 above, each rerun as listed |
| lean formal proof | `lake build` completed successfully (Lean 4.14 + Mathlib), no `sorry` in LeanProof/ |
