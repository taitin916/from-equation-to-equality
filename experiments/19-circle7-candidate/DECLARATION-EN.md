# Circle 7 — the candidate algorithm (frozen declaration)

Question: does one frozen algorithm, with a declared exponent, stand
against the hardest known cases its author did not choose? This
circle puts the method in front of Cook's formulation directly:
"Is there a single algorithm A and a fixed constant k such that, for
every Boolean formula F in CNF of size m bits, A decides whether F
is satisfiable in at most m^k steps?"

## The candidate (frozen code, declared exponent)

One code (`run.py`), two declared kernels sharing one step counter
and one exponent claim, k = 3:

- SAT kernel: DPLL with unit propagation by full clause scan,
  dynamic max-occurrence branching variable, majority polarity
  first. Steps = clause inspections + assignments + n per node
  (assignment-array copy).
- SUBSET kernel: meet-in-the-middle hash archive over the two
  halves. Steps = archive entries processed building both halves +
  complement lookups.

Size m in bits, declared encoding: SAT, each clause costs
3*(ceil(log2(n+1))+1)+1 bits; SUBSET, each weight and the target
cost bit_length+1 bits.

## Cases (not chosen by the author)

- SAT: unplanted random 3-SAT at alpha = m/n = 4.26, the known
  hardest ensemble, n in {40, 55, 70, 85, 100}, 20 cases per size,
  seeds 71000000 + n*1000 + rep.
- SUBSET: weights uniform in [1, W], W = round(2^n/sqrt(n)) — at
  the door of circles 1-3 — planted target, n in {24, 30, 36, 42},
  10 cases per size, seeds 71100000 + n*1000 + rep.

140 planned cases. Step cap (SAT): 100,000,000 counted steps; a case
hitting the cap is censored and counted in censored_fraction, never
silently dropped. Feasible sizes and the cap are declared here,
before the run. Python 3.12, standard library only.

## Verification

Every YES returns its solution, checked directly. Every SAT NO is
re-decided by a second independent DPLL (reversed clause order,
max-occurrence branching with highest-index tie-break, minority
polarity first); every SUBSET NO by an independent sorted-list
meet-in-the-middle. No external SAT solver is installed in this
environment; that limit is named here, not hidden.

Amendment before any main result: the first frozen verifier used
min-occurrence branching and did not finish verification of large
UNSAT cases in feasible time (main run stopped after ~6 minutes
with no results file written and no case outcome observed). The
verifier above replaced it; grid, seeds, candidate, exponent and
predictions are unchanged, and this declaration was re-frozen
before the main run restarted.

## Calibration (separate, before freezing, not in results)

Seeds 70000000... Both kernels matched brute force 120/120 at
n <= 16, solutions verified. Median steps on calibration sizes:
SAT 15,796 / 18,478 / 307,528 at n = 30/45/60; SUBSET 2,722 /
18,596 / 142,810 at n = 20/26/32. The grid discriminates growth.
Reproduce with `python3 run.py --calibration`.

## Predictions (the candidate's claim, locked, losable)

- P1 (the bound): steps <= m^3 in every completed case, both
  families.
- P2 (the slope): the log-log slope of median steps against median
  m bits, last size interval, is no larger than the first interval,
  in each family. A polynomial algorithm's slope settles at its
  exponent; a growing slope is the signature of super-polynomial
  growth arriving.

Losing: P1 fails if any completed case exceeds m^3. P2 fails if the
last-interval slope exceeds the first-interval slope in either
family. delta = fraction of planned cases with steps > m^3,
reported beside censored_fraction at equal size. Rerun must
reproduce results.csv and results.json byte-identically (no
wall-clock fields). No publication. No change to the repo owner's
text.

## Expected loss, written before the run

The loss is the expected outcome, by all experience to date. P1 may
survive these feasible sizes — m^3 is a large number at these m —
and surviving proves nothing, because the question says "however
large". P2 is expected to fail: both kernels are exponential in n
while m grows near-linearly (SAT) or near-quadratically (SUBSET) in
n, so the slope must grow with size. If P2 fails as expected, the
candidate is written into "try and avoid" as it stands: a frozen
algorithm meeting the hardest ensembles, with its growth measured,
not a proof in either direction.
