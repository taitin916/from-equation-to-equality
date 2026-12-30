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
