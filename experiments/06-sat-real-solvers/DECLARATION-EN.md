# SAT on Real Solvers — Declaration (FROZEN 2026-12-30)

Status: FROZEN before main run. δmax=0.10, budget=30s/instance/arm, 30 instances/size (10 per family per size, 90 total), no kissat. Primary solver Minisat22 (calibration solver); CaDiCaL/Glucose only for UNSAT cross-check. A1 phases=majority polarity per variable. A2: 5s A1-phase pass, archive records failure, then fresh default pass for remaining 25s (total 30s). Ground truth: planted assignment; SAT models verified against CNF; UNSAT only counted truth if second solver reproduces; otherwise truth unknown/censored.
Calibration only has run (see below), per the calibration clause adopted
2026-12-29 in the fixed checklist: a separate calibration problem from the
same family at the intended difficulty, on the plain solver alone, not
entering the result.

## Governing equation

- γ (goal): measure whether a *declared inclination* changes outcomes on
  real CDCL solvers — specifically false refusals under a fixed budget —
  not merely speed.
- μ (inclination): the factor that moves (arms below).
- A (archive): instance generators with fixed seeds, solver versions,
  verbatim run logs, ground-truth certificates.
- δmax: proposed 0.10 false-refusal rate per arm.
- π (policy): verification first (model checked / UNSAT cross-checked by a
  second solver), deficiency second, cost (time/conflicts) third.
- κ (confirmation): independent checker script verifies every SAT model
  against the CNF; every UNSAT verdict reproduced by a second solver
  (CaDiCaL vs MiniSat) with a long budget before it counts as truth.

## Solvers available locally (checked 2026-12-29)

No system binaries (minisat/glucose/cadical/kissat absent). Installed
locally in a venv: python-sat 1.9.dev28 (Python 3.12.3), giving real CDCL
solvers Minisat22, Glucose3, Cadical153, MapleCM, all exposing
`set_phases` (initial polarity = declared inclination). Kissat not in
python-sat; adding it needs a source build.

## Calibration (run, not part of result)

Random 3-SAT, clause/variable ratio 4.26 (phase transition), Minisat22
default, 10 instances/size, 10 s budget, seeds fixed
(`calibration.py`, `calibration-results.json`):

| n vars | median time | max | median conflicts | SAT/UNSAT/timeout |
|---:|---:|---:|---:|---|
| 50  | 0.0006 s | 0.001 s | 64 | 2/8/0 |
| 100 | 0.0011 s | 0.004 s | 154 | 8/2/0 |
| 150 | 0.012 s  | 0.023 s | 1,351 | 8/2/0 |
| 200 | 0.148 s  | 0.77 s  | 15,185 | 7/3/0 |
| 250 | 4.56 s   | 9.74 s  | 363,812 | 3/7/0 |
| 300 | 7.52 s   | 10 s (cap) | 505,072 | 6/0/4 |

Reading: region declared **at threshold** for n = 250–300 under a 10 s
budget; n ≤ 150 is easy ([known], would measure nothing — exactly the
ceiling the calibration clause exists to catch). Note the SAT fraction in
this small calibration sample is noisy; ground truth in the main run comes
from planted instances + cross-solver verification, not from the ratio.

## Instances (main run, proposed)

1. Random 3-SAT ratio 4.26, n ∈ {200, 250, 300}, 30 instances/size,
   seeds declared in advance.
2. Planted SAT at same sizes/ratio (planted assignment = ground truth;
   a timeout/refusal on these is a *false refusal* by construction).
3. UNSAT-leaning ratio 4.6, same sizes (verdicts cross-checked).

## Arms (one factor moves: inclination)

- **A0 default**: Minisat22 / Glucose3 / Cadical153 as shipped.
- **A1 declared inclination**: initial phases set from a declared rule
  (e.g. majority polarity per variable in the CNF), stated before running,
  via `set_phases`. Same solver, same budget.
- **A2 archive-guided restart**: first pass short budget; archive of
  conflict-heavy variables / failed phases from pass 1 sets phases for
  pass 2 within the same total budget. Archive contents logged verbatim.

Budget: 30 s/instance total per arm (proposed), identical across arms.

## Measurements

Per instance × arm: verdict, wall time, conflicts, decisions, restarts.
Governing numbers, declared before running:

- **False-refusal rate** (timeout or wrong verdict on ground-truth SAT)
  = δ, with **censored_fraction** (timeouts / total) beside it at equal size.
- Discovery: correct verdicts / total. Sorting/cost: median time and
  conflicts among correct verdicts.
- Wrong-direction count: verdicts contradicting ground truth (must be 0
  for a sound solver; any occurrence stops the run and is reported).

Prediction (losable): A1/A2 reduce false refusals vs A0 at n=250–300
without increasing median conflicts among solved instances by >25%.
Losing condition: false-refusal rate of A1 and A2 ≥ A0 at threshold
sizes, or any gain bought only by >25% conflict cost — then declared
inclination, in this form, does not help real solvers and we say so.
The losing condition applies: Scope loses if its directions lead wrong,
not if reservations prove correct.

## Controls and honesty rules

- Same instances, seeds, budget, machine for all arms; arm order rotated.
- Given facts supply tools, not the load-bearing step: no arm receives the
  planted assignment or ground truth.
- Calibration instances excluded from the main set (different seeds).
- Full logs hashed before scoring; scorer reads logs + ground truth only.
- Python 3.12.3, python-sat 1.9.dev28, stdlib otherwise; declared here.

## Gates

Freeze, first run, and any commit/push need approval. Blanks:
δmax (proposed 0.10), budget (proposed 30 s), instances/size
(proposed 30), kissat build yes/no.
