# Laws Predicted Before They Were Seen

## Measurements from the closed circles of the deficiency equation

**Ali Sheikh — co-authored Humanity**

## Abstract

This paper collects seven closed circles of measurement. In each circle a
law was written down, with numeric predictions and losing conditions, frozen
by SHA-256 before the main run, calibrated on separate cases that never
entered the result, and then measured. The number of subset-sum solutions is
predicted from the weights of a single case to a median accuracy of about
one part in ten thousand. At the door, where the count falls to about ten,
its whole distribution is Poisson around the planted key. The effort of
searching is predicted from the same weights. The conversion between two
questions, the price of information against deferral, the door of planted
SAT and its median, and one frozen candidate algorithm facing Cook's
formulation were measured the same way. Three predictions lost under their
declared conditions, and each loss named the correct next number. The code,
declarations, locks, and results of every circle are in the repository
`from-equation-to-equality`, under `experiments/`, and every number here
reruns.

## The protocol

Every circle ran under one protocol. A declaration states the goal, the
inclination, the archive, the permitted deficiency, the prediction, and the
losing condition before any main run. Calibration runs first, on separate
seeds, and must discriminate: if the calibration cannot tell the predicted
law from its alternative, the session stops before freezing. The declaration
is then frozen with a SHA-256 lock. The script writes only inside its own
folder, carries no device paths, and a rerun must reproduce the results
identically. Every δ is reported beside its censored fraction at equal size:
δ measures the deficiency of achievement inside the declared limits, and the
censored fraction measures the deficiency of specification — what the
question itself left outside. Reservations stand last.

## The circles at a glance

| Circle | Law predicted before the run | Result | Code |
|---|---|---|---|
| 1. Door law | S ≈ 2ⁿ ÷ (W√n); effort ≤ nW | Held; median ratio 0.850–1.350 at the boundary | `experiments/01-subset-door-law/run.py` |
| 1. Constant | c(W) is the median constant | **Lost**, all three predictions | `experiments/09-door-constant/run.py` |
| 1. Constant II | Conditional variance repairs the constant | Held, median q ≈ 0.990–0.997 | `experiments/10-door-constant-II/run.py` |
| 1. Constant III | Edgeworth term removes the missing 1% | Held, median q₂ within 0.00015 of 1 | `experiments/11-door-constant-III/run.py` |
| 2. Poisson at the door | S = 1 + Poisson(λ) | Held, all five predictions | `experiments/12-circle2-poisson/run.py` |
| 3. Effort | Effort = Σ (1 − exp(−λ(s))) up to the target | Held, pooled median ratio 1.0004 | `experiments/16-circle3-effort/run.py` |
| 4. Question distance | Joint probability closes the d2 error below 0.005 | Held, error 0.0004 | `experiments/13-circle4-distance/experiment.py` |
| 5. River, second number d | Premium d closes half the gap | **Lost**, closed 0.5% | `experiments/14-circle5-river/experiment.py` |
| 5b. River, second number L | Capacity L closes at least a quarter | Held, closed 29.1% | `experiments/15-circle5b-river-L/experiment.py` |
| 6. SAT door | First moment counts planted solutions; door located | Five held, one **lost** at the smallest size | `experiments/17-circle6-sat/run.py` |
| 6b. SAT median | Lognormal formula predicts the median | Held, all five predictions | `experiments/18-circle6b-median/run.py` |
| 7. Candidate algorithm | One frozen algorithm, declared exponent k = 3 | Bound held on 140 cases; slope **lost** in both families | `experiments/19-circle7-candidate/run.py` |

## Circle 1 — The door law, and its constant

For subset-sum with n weights drawn uniformly from 1..W and a planted key,
the number of solutions S obeys

    S ≈ 2ⁿ ÷ (W√n),

and the effort of the dynamic program — the distinct sums visited up to the
target — never exceeds nW. Both were declared before the run. At the
boundary W = 0.1 × 2ⁿ ÷ √n, where the law predicts about ten solutions, the
median ratio of actual to predicted was 1.150, 1.350, 0.850, and 1.100 at
n = 14, 18, 22, 24, inside the declared band [0.5, 2] at every size. At
c = 10 the planted key stood alone, S = 1, in 9, 10, 8, and 7 of 10 cases,
as declared. The effort ceiling held in all 230 cases; the largest effort
reached 0.353 of nW, and the ratio settled near one quarter, because the
planted target sits near a quarter of the maximum sum and the sums saturate
below it. δ = 0.000 beside censored_fraction = 0.000.

The constant in front of the law was then derived from the central limit
theorem and frozen: c(W) = W ÷ √(2πV), tending to √(48÷10π) ≈ 1.2361. It
lost. All three predictions failed under their declared conditions: at
n = 40 the median ratio r sat +0.0795 above c(W) at W = 200, outside the
declared ±0.05; the distance did not shrink with n; and the planted target
did not behave as the derivation assumed. The same numbers showed what was
true instead: c(W) is the constant of the mean, and the median sits above it
by a stable amount, 1.26–1.31. The derivation had priced the randomness of
the weights, but in each case the weights are drawn once and fixed; the
count runs over subsets alone.

Circle 1 was therefore reopened with the conditional variance. For fixed
weights x₁…xₙ,

    μ_c = Σxᵢ ÷ 2,        σ_c² = Σxᵢ² ÷ 4,
    S_pred(t) = g × 2ⁿ ÷ (σ_c√(2π)) × exp(−(t − μ_c)² ÷ (2σ_c²)),

with g the greatest common divisor of the weights. On fresh seeds, 2,100
cases, all four predictions held: median q = S ÷ S_pred at n ≥ 24 was
0.9894–0.9900 at the center and 0.9959–0.9974 at the planted target, inside
1 ± 0.02, and the distance from 1 shrank between n = 24 and n = 40 at every
W. One percent was still missing at the center, constant in sign.

That percent was the kurtosis term. With γ₂ = −2Σxᵢ⁴ ÷ (Σxᵢ²)² and
z = (t − μ_c) ÷ σ_c, the Edgeworth correction

    S_pred₂ = S_pred × (1 + γ₂÷24 × (z⁴ − 6z² + 3))

was frozen and run on new seeds. Median q₂ at n ≥ 24 came out between
0.999854 and 0.999906 across both versions and all three W — a distance
from 1 of about 0.00013, forty times inside the declared band, and about
75 times closer than session II at the center. The number of solutions of a
single case is computed from its weights before the run, to a median
accuracy of one part in ten thousand. Circle 1 is closed: a law that held,
a constant that lost in the open, a conditional variance that held, and a
correction that held.

## Circle 2 — Poisson at the door

At the door itself, W = c × 2ⁿ ÷ √n with c in {0.03, 0.1, 0.3}, the count
falls to about ten and the normal approximation stops. The distribution was
predicted whole: S = 1 + X, where 1 is the planted key and X is Poisson
with mean λ, λ taken case by case from the Circle 1 equation. Calibration
separated this form from the alternative λ − 1 before freezing. On 6,000
cases counted exactly by meet-in-the-middle, all five predictions held:
Kolmogorov–Smirnov distance 0.0145–0.0267 pooled at n ≥ 24 against a
declared limit of 0.055; the largest single-cell distance 0.0438 against
0.085; P(S = 1) within 0.0068 of prediction; the mean of the other
solutions within a ratio 0.9723–1.0213 of λ; and dispersion 0.9109–1.0511
around the Poisson value 1. The alternative λ − 1 lost on the same numbers,
its distance reaching 0.1747. δ = 0.0643 beside censored_fraction = 0.0000.
The door is measured from its far side to its near side: many solutions by
the conditional normal law, few solutions by Poisson around the key.

## Circle 3 — Effort

Circle 1 explained the number of solutions, not the effort. The effort —
distinct sums the program visits up to the target — was predicted from the
weights by Poisson occupancy: for each sum s, λ(s) is the Circle 1
conditional count at s, the probability that s is visited at all is
1 − exp(−λ(s)), and the expected effort is the sum of that up to the
target. When λ is large across the range the effort approaches the target
itself; when λ is small it approaches the number of distinct subsets,
about 2^(n−1); and the transition sits near the door. On 360 cases all four
predictions held: median effort over predicted between 0.9959 and 1.0036 in
every cell, pooled median 1.0004; saturation e÷(T+1) fell from 0.867 at
c = 0.001 to 0.041 at c = 10, crossing 0.4 between c = 0.1 and c = 1; and
at c ≥ 3 the effort stood at 0.997–1.045 of 2^(n−1). δ = 0.0056 beside
censored_fraction = 0.0000. The work of searching is itself computed before
the search.

## Circle 4 — The distance between two questions

Failure rows of one question answer another question at a rate that falls
with the distance between them: conversion 1.000, 0.923, 0.442, 0.005 across
the ladder d0–d3, predicted in advance within 0.019. The remaining error at
d2 carried the same sign in calibration and in the run, because the two
conditions — at most k elements, and containing the first element — speak
about the same size, and the prediction had multiplied their probabilities
as if independent. The correction changed one line: the joint probability,
computed directly. Frozen before the run on new seeds, the d2 error fell
from 0.018664 to 0.000403, more than ten times inside the declared limit of
0.005, and the product form overestimated again on the same run, by
+0.018625. The cause was the independence assumption, not the seeds.
δ at d2 = 0.556823 beside censored_fraction = 0.664014: most failure rows
still do not convert at that distance, and the bank of questions left
outside is wider than the rows — specification deficiency standing beside
achievement deficiency, at equal size.

## Circle 5 — The river and the second number

The rule "information if cheap, deferral if dear" scored 0.87487 against a
vector-nomination ceiling of 0.88140, and the best possible threshold on
the fee alone reached 0.87497: the threshold had spent nearly all it could,
and the remaining gap of 0.0065 lived in the other numbers. The first
candidate for a second number, the deferral premium d, lost under its
declared condition: the rule k ≤ H/10 + 0.5·d closed 0.5% of the gap, not
half. A new circle with a new declaration put the late capacity L in that
place, and wrote the oracle ceilings of four number-groups into the
declaration before freezing — (H,k) closes 1.5% of the gap, (k,L) 29.8%,
(H,k,L) 38.5%, (H,k,d,L) 38.7% — so that a loss would show whether it came
from L itself or from the shape of the threshold. The frozen rule
k ≤ H/4 − L closed 29.1% of the gap, above the declared quarter, with zero
guarantee violations: the guarantee stands as an acceptance condition only,
never as the ranking number. The linear threshold captured about three
quarters of what the ideal (H,k,L) ceiling captures, so the remainder is
loss of threshold shape, not loss of L; and adding d above (H,k,L) buys
0.2% of closure, agreeing with the Circle 5 loss. δ = 0.123232 beside
censored_fraction = 0.095486.

## Circle 6 — The door of SAT, and its median

Planted 3-SAT was counted exactly. The naive first moment, 2ⁿ × (7/8)ᵐ + 1,
held at α = m/n ≤ 3, median over naive between 1.076 and 1.482 inside the
declared [0.67, 1.5]; and its known failure was written into the
declaration before the run and then observed: at α ≥ 5 the median stood
2.548–4.878 times the naive value, because planting conditions the clauses
and assignments near the key survive more often than 7/8. The corrected
conditional mean, summed over Hamming shells around the key, held in every
cell, mean over corrected between 0.816 and 1.166. One prediction lost: the
median at α = 5, n = 16 came out 7, below the declared floor of 8. The door
of planted SAT — median near ten solutions — sits between α = 5 and 6, not
at the famous threshold 4.26, where the median was 22–61.5. Two different
questions, two different doors: 4.26 asks whether a solution exists in
unplanted random formulas; the door here asks where the planted count falls
to about ten.

The median also pulls away from the mean as n grows — median over mean fell
from 0.89 to 0.52 at α = 4.26 between n = 16 and n = 24 — because most
cases hold few solutions and a few cases hold very many and drag the mean
up. Circle 6b predicted the median itself. Exact first and second moments,
conditioned on the key, fed three frozen median formulas; calibration
separated them before freezing, the gamma form reaching a median-over-
predicted of 2.45 where the lognormal stayed closest. On 4,000 fresh cases
all five predictions held: median over lognormal prediction between 0.775
and 1.075 across twenty cells; typical log error 0.097, about ten percent,
against 0.176 for gamma; and at α = 4.26 the median-over-mean ratio fell
0.674 to 0.525 between n = 20 and n = 32, a ratio of 0.78, exactly the
declared lognormal ratio, while the coefficient of variation grew 1.100 to
1.623. The mechanism is measured: pair correlations near the key inflate
the variance faster than the mean. δ = 0.3073 beside censored_fraction =
0.0000 — the spread of a single case is wide by nature, and the formula
closes the median, not every case. Circle 6 is closed.

## Circle 7 — The candidate algorithm

The last circle put the method in front of Cook's formulation directly: one
algorithm A, one fixed constant k, every CNF formula of size m bits decided
in at most m^k steps. One frozen code, two declared kernels — DPLL with
full clause scanning for SAT, meet-in-the-middle with a hash archive for
subset-sum — one step counter, declared exponent k = 3. The cases were not
chosen by the algorithm's author: unplanted random 3-SAT at α = 4.26,
n = 40 to 100, and subset-sum at the door, W = 2ⁿ ÷ √n, n = 24 to 42; 140
cases, size measured in bits under a declared encoding. Every "yes" carries
its verified solution; every "no" was re-decided by a second independent
DPLL. The bound held: steps never exceeded m³ in any case, the largest
ratio reaching 0.0000110 in SAT and 0.00111 in subset-sum — and, as written
before the run, that proves nothing, because the question says "however
large". The slope lost, in both families, under its declared condition: the
log-log slope of median steps against median m in the last interval against
the first was 5.017 against 4.985 in SAT, and in subset-sum it rose
strictly, 4.518, 5.732, 6.871 — above the declared exponent 3 from the
first interval onward. The loss arrived where it was written to arrive:
not in the bound, but in the slope. The candidate stands in "not
recommended" as it is. δ = 0.0000 beside censored_fraction = 0.0000.

## What the losses taught

| Loss | Declared condition | What it named |
|---|---|---|
| The constant c(W) | Median outside ±0.05 at n = 40 | The variance is conditional on fixed weights |
| The premium d | Closing less than half the river gap | The capacity L is the second number |
| The SAT door floor | Median below 8 at α = 5, n = 16 | The door sits between α = 5 and 6 |
| The candidate slope | Log-log slope rising with size | The bound is not the question; the slope is |

Scope loses when its directions lead wrong, not when its reservations prove
correct. By that condition these circles did not lose: every loss pointed at
the next number, and the next number, frozen in a new declaration, held.

## The equation

    The equation = the goal + the inclination + the archive
                 + the deficiency + the confirmation

with deficiency a pair: the deficiency of specification, what the question
left outside when it was drawn, and the deficiency of achievement, what was
not reached inside the limits already drawn. The second can vanish while
the first stands. No question without a scope, and the scope is the
deficiency the question carries. These circles are that sentence measured:
each law above holds inside its declared scope, each loss marks where the
scope was drawn wrong, and the deficiency was never removed — it moved.

## Reservations

These are measurements at finite sizes, on planted distributions, under
declared encodings. There is no formal proof in Lean 4 here, and no general
theory linking G = (μ, γ, A, δmax, π) to the separation or equality of P
and NP as n → ∞; the circles map the scopes of the official question and do
not solve it. The subset-sum formulas predict medians and distributions, not
every single case; the factor g for weights with a common divisor above 1
was never exercised, no such case occurring in 2,100 draws. The Poisson law
was measured at c in {0.03, 0.1, 0.3} and n ≤ 32. Effort saturation does
not complete even at c = 0.001, because the planted target usually sits
below the mean; "effort ≈ target" is a limiting description, and the
formula, not the description, is what held. The question-distance
correction transfers a calibration ratio across fresh seeds; it removes the
independence assumption, it is not a closed-form derivation. The river
grid is deterministic and finite; the 29.1% closure is narrow above its
declared quarter. Planted SAT is not unplanted random SAT: the door between
α = 5 and 6 belongs to the planted question, and the median formula closes
the median within about ten percent while single cases spread by more than
a factor of three in δ = 0.3073 of cases. The candidate algorithm's slope
was measured over five SAT sizes and four subset-sum sizes, its "no"
answers checked by a second DPLL rather than an external solver, and a
rising finite slope is a measurement, not an asymptotic proof. Every number
above can be rerun from the code beside it; where a number is wrong, the
flawed line can be named, and the rest stands. The equation is neither
claimed wholly right nor shown wholly wrong by these reservations: try
first.

My deficiency is that I cannot try this for you, so try it yourself.
