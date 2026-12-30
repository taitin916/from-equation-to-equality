# Declaration — Information If Cheap, Deferral If Expensive

Frozen before the main run. Calibration runs first on separate cases and
does not enter the result.

## Question

In the river family, when should a decision-maker buy information and
when defer commitment? This experiment declares from the start what the
previous experiment discovered late: **choice is by the full outcome
vector; the guarantee is only an acceptance condition.**

## Model

- H houses; budget B; prep cost p per pot; transport fee f per pot from
  a declared set of three values, actual value unknown at order time.
  No frequencies are assumed; the three answers are the outcome vector,
  weighted equally only as a declared summary of that vector.
- Delivered pots are capped by houses, pots prepared, and budget.
- Policies inside each arm choose by the full outcome vector:
  lexicographically maximize the sorted outcomes (worst first, then the
  next), then minimize worst-case spend. Information chooses optimally
  for the learned fee.
- Arms:
  1. **Blind commit**: one prep count before f is known.
  2. **Always information**: pay fee k from the same budget, learn f,
     then choose.
  3. **Always deferral**: prep now; after f is announced, add up to L
     pots at premium d each.
  4. **Rule**: buy information if k <= H/10, otherwise defer. The rule
     sees only declared parameters, never the actual f.
  5. **Vector nomination** (sanity ceiling, not a competitor): choose
     the best of blind/information/deferral by outcome vector from
     declared parameters.
- **Guarantee as acceptance condition only**: an arm's outcome is
  accepted only if its worst-case delivered is at least blind's
  worst-case. If information or the rule's chosen arm fails acceptance,
  the strategy falls back to blind in that scenario. The guarantee
  never ranks accepted arms; the outcome vector does.
- Governing number: mean served fraction over the outcome vector,
  aggregated over scenarios. δ = unserved fraction over all answers.
  censored_fraction beside δ at equal size: unserved fraction under
  free information (the resource ceiling no strategy can cross).

## Grid (deterministic enumeration, no sampling)

- H in {10, 20, 40}; p in {4, 6, 8}
- Fee sets: {3,4,5}, {2,4,6}, {4,5,8}
- Budget B = round(H * (p + f_mid) * t), t in {0.85, 0.95, 1.00, 1.05}
- Information fee k in {0, 1, 2, 3, 5, 8, 10, 15, 20}
- Late premium d in {0, 1, 2, 3}; late capacity L in
  {1, ceil(H/10), ceil(H/4)}

## Calibration (separate, first, excluded from results)

1. Reproduce the original river case: H=10, B=100, p=6, fees {3,4,5}:
   blind outcomes guarantee 9; free information 10/10/9; deferral
   (L>=1, d=0) 10/10/9.
2. Brute-force cross-check of deferral guarantee on small grids.
3. Probe: information and deferral mean outcomes must differ somewhere
   in a probe grid (region discriminates), else stop and redesign.

## Predictions (frozen, losable)

- P1 (the rule): the rule's mean served fraction exceeds both
  always-information and always-deferral by at least 0.002.
- P2 (crossover): mean deferral-minus-information outcome increases
  with k: it is negative at k in {0,1} and positive at k in {15,20}.
- P3 (threshold scales): the crossover fee k* (first k where deferral
  mean >= information mean, per H) is non-decreasing in H.
- P4 (acceptance bites): the guarantee filter changes the information
  strategy's choice in at least 5% of scenarios with k >= 5.
- Sanity (by construction): vector nomination mean >= every strategy.

## Losing conditions

- P1 fails: rule mean <= max(always-information, always-deferral);
  the cheap/expensive rule adds nothing over the better single habit.
- P2 fails: no sign change across k; one arm dominates at every price
  and there is no door to locate.
- P3 reversed: k* decreases with H; the threshold does not scale as
  declared and k <= H/10 is the wrong form.
- Any calibration mismatch: run invalid, fix and re-freeze.

## Publication rule

Publish only working experiments: script reruns, numbers reproduce.
Reservations last, symmetric. Nothing is published by this run.
