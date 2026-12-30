# Declaration — The Door Is a Relation: Information, Deferral, and Nomination

Frozen before the main run. Calibration runs first on separate cases and
does not enter the result.

## Question

In the river case, deferring one pot matched free information: the door
was a deadline, not a fact. Generalized: across houses, budgets, prep
costs, fee spreads, information fees, late-prep premiums, and late-prep
capacity, when does deferring commitment beat buying information, and
when does the door close?

The deficiency is in the relation — between budget tightness, fee
spread, information price, and late capacity — not in any single arm.

## Model (both directions, built and read in one movement)

- H houses; budget B; prep cost p per pot; transport fee f per pot,
  f in a declared set of three values, actual value unknown at order
  time; no frequencies are assumed.
- Delivered pots are capped by houses, pots prepared, and budget.
- Arms, all choosing before f is known except where stated:
  1. **Blind commit**: choose prep count x maximizing worst-case
     delivered; tie-break lowest worst-case spend.
  2. **Buy information**: pay fee k from the same budget, learn f,
     then choose x optimally for that f.
  3. **Defer commitment**: prep x now; after f is announced, prep up
     to L additional pots at p + d each; choose x maximizing
     worst-case delivered.
  4. **Scope nomination**: before f is known, compute each arm's
     guaranteed outcome from the declared parameters (the action at
     every answer, written in advance), nominate the arm with the
     highest guarantee; tie-break lowest worst-case spend, then
     deferral over information over blind (prefer the door that stays
     open). Nomination uses parameters only, never the actual f.
- Governing number: guaranteed delivered (worst fee). δ = unserved
  houses in the worst case / H, aggregated over scenarios.
  censored_fraction beside δ at equal size: share of scenarios where
  even knowing f for free cannot serve all houses (resource-censored;
  information cannot fix them). Mean over fees is reported descriptively
  only — no frequencies exist, so it decides nothing.
- δmax = 0.10 for the nomination arm (declared before the run).

## Grid (deterministic enumeration, no sampling)

- H in {10, 20, 40}; p in {4, 6, 8}
- Fee sets: {3,4,5}, {2,4,6}, {4,5,8}
- Budget B = round(H * (p + f_mid) * t), t in {0.85, 0.95, 1.00, 1.05}
- Information fee k in {0, 1, 2, 5, 10}
- Late premium d in {0, 1, 2, 3}; late capacity L in
  {1, ceil(H/10), ceil(H/4)}

## Calibration (separate, first, excluded from results)

1. Reproduce the original river case: H=10, B=100, p=6, fees {3,4,5}:
   blind guarantee 9; free information outcomes 10/10/9; deferral
   (L>=1, d=0) outcomes 10/10/9.
2. Brute-force cross-check of every arm on small random-free grids
   against exhaustive policy enumeration; zero mismatches required.
3. If calibration shows every arm identical everywhere (region too
   easy / door invisible), stop and redesign before the main run.

## Predictions (losable)

- P1: Where k >= 2, d <= 1, and L >= ceil(H/10), deferral's guarantee
  is >= paid information's in at least 60% of scenarios, and strictly
  greater in at least 15%.
- P2: Where d >= 3, or L = 1 with H = 40, deferral's guarantee equals
  blind's in at least 80% of scenarios (the door has closed; deferral
  adds nothing).
- P3: Nomination's δ improvement over blind is concentrated at budget
  tightness t in {0.95, 1.00}: mean improvement there exceeds mean
  improvement at t in {0.85, 1.05}.
- Sanity (known by construction, not a discovery): nomination
  guarantee >= each single arm in every scenario.

## Losing conditions

- P1 share < 50%, or strict-greater share < 5%: deferral does not beat
  paid information in the stated region; the river case was a point,
  not a region.
- P2 equality share < 60%: the door stays open where we said it closes.
- P3 reversed: nomination value is not where the relation is tightest.
- Any calibration mismatch: run invalid, fix and re-freeze.

## Publication rule

Publish only working experiments: script reruns, numbers reproduce.
Reservations last, symmetric. Nothing is published by this run.
