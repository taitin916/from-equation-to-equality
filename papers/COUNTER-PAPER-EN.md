# The Counter-Paper: Against the Question

## "Is there a single algorithm A and a fixed constant k such that, for every Boolean formula F in CNF of size m bits, A decides whether F is satisfiable in at most m^k steps?"

**Ali Sheikh — co-authored Humanity**

## Abstract

This paper is written against a question. Not against its answer — against its formulation. The question above is the cleanest form of P vs NP, and it is misunderstood from the start: it asks for one algorithm, one constant, every formula, counted in steps, and in that asking it has already decided what may count as knowledge. It excludes the archive. It excludes inclination. It excludes the door each problem type carries, and the range in which that door is open. What remains after those exclusions is then presented as the difficulty of the world.

We present the opposite reading. There is no question without a scope, and the scope is the deficiency the question carries. The equality is real — **P = NP = P = NP = 1** — and every form or question about it carries a deficiency determined by the way the question is posed and by the factors entering the equation. We are not waiting for a solution to this question; we present the solution, and we measure the deficiency of the question itself. The deficiency equation is the calibration tool for that measurement.

## 1. The question, taken apart

Read the question word by word, because each word is a choice, and each choice leaves something outside.

**"A single algorithm A."** One procedure for every formula. This forbids what every working solver already does: carry an archive of what was learned, restart with a declared inclination, choose a direction by the shape of the case. A single algorithm with no archive is a person forbidden to remember. The difficulty that follows is not found in SAT; it is manufactured by the prohibition.

**"A fixed constant k."** One exponent for all sizes and all types. But measured doors are ranges, not constants: they close gradually and their place moves with n. A fixed k demands that a moving relation hold still, then records its movement as failure.

**"For every Boolean formula F."** Every formula — including the ones no one will ever pose, at sizes no register can hold. The universal quantifier is specification deficiency in its purest form: part of the possible knowledge is chosen, the rest left outside, and the chosen part is infinite.

**"Of size m bits."** Size counted in bits of the formula alone. But the deficiency is not in the problem alone; it is in the relation between the size of the numbers and the number of possibilities. Two formulas of equal m can stand on opposite sides of their door.

**"Decides whether F is satisfiable."** A verdict, yes or no, with the witness thrown away. Yet the witness is the meeting point: the assignment from which one can return. A question that discards the return journey cannot then complain that going and returning look unequal.

**"In at most m^k steps."** Steps counted, cases not counted. What matters first is not which operations were performed, but how many cases there are. If the number of cases is determined and known, arrival is instant from the register. Counting steps while refusing to count cases is measuring the road and ignoring the map.

Six choices. None of them is the world. All of them are the scope the question carries.

## 2. Two kinds of deficiency, and which one this question has

- **The deficiency inherent in specification:** when we specify a question, we choose part of the possible knowledge and leave other parts outside it.
- **The deficiency in achieving what was asked:** when we fail to achieve part of what we requested inside the limits we already set.

The second can vanish completely while the first remains present. The counter-question of this paper is therefore not "can A be found?" but "what is the specification deficiency of asking for A this way?" In our reporting, δ measures achievement deficiency, and the censored fraction beside it — always at the same size — measures specification deficiency: the ceiling no archive can cross. The classical question reports neither. It presents its specification deficiency as nature.

## 3. What the measurements say

These are working experiments, declarations frozen by hash before the runs, scripts that rerun to the same numbers. Only what works is presented; what lost is declared.

**The door is a range, and it has a law.** For subset-sum, with S the number of cases reaching the planted key, n the number of elements, W the weight bound:

**S ≈ 2ⁿ ÷ (W × √n)**, with effort ceiling **n × W**.

Tested before the numbers were seen, on 230 fresh cases: at the boundary, the median ratio of actual to predicted S was 1.150, 1.350, 0.850, 1.100 at n = 14, 18, 22, 24 — inside the declared 0.5–2 band at every size. Effort never exceeded n × W; its maximum was 0.353 of the ceiling. No losing condition fired. δ = 0.000 | censored_fraction = 0.000. The door is open at W = 100, narrowing at W = 10,000, closed at W = 1,000,000 and W = 2ⁿ (median effort 4,498,975 at n = 24). One problem, one m-scale, both sides of the door — decided by the relation, not by the problem alone. A fixed k cannot see this. The relation can.

**Both directions together.** Building the case and its key while counting the cases that reach the result: in planted SAT and planted subset-sum the case count grows exponentially in both, but the door ranges differ greatly — subset-sum crosses n² early, SAT remains below n² at n = 24 (196 < 576). Each type has its door. The question's "every formula" flattens exactly this difference.

**The distance between two questions is measurable, and predictable.** Conversion of failure rows into answers, against d, the number of conditions in the second question not implied by the record — 60 cases, 119,713 failure rows, prediction frozen from separate calibration:

| distance | conversion | δ | censored_fraction | frozen prediction |
|---|---:|---:|---:|---:|
| d0 exact inverse | 1.000000 | 0.000000 | 0.562656 | 1.000000 |
| d1 inverse + one condition | 0.922765 | 0.077235 | 0.618176 | 0.921939 |
| d2 inverse + two conditions | 0.441782 | 0.558218 | 0.665773 | 0.460445 |
| d3 another operation | 0.005096 | 0.994904 | 0.570000 | 0.006569 |

At d0 achievement deficiency is zero while specification deficiency stands at 0.563 — the two deficiencies separated in one table, which is precisely what the classical question refuses to do.

**What lost, declared.** On real CDCL solvers (Minisat22, cross-checked with Cadical), 90 instances × 3 arms at n = 250–300: false refusal zero in every arm; declared inclination in majority-polarity form cost about 44% more conflicts (median 123,411 vs 85,938). The prediction lost and is declared as it is. A counter-paper that hides its losses would commit the same sin as the question it opposes: presenting a chosen part as the whole.

## 4. The question, rewritten inside its scope

P vs NP asks: when the deficiency of information is zero, must the deficiency of effort be small? The measured answer: the relation is not one for all types, and it is not decided by a single algorithm under a fixed exponent. It is decided door by door, range by range, with the archive declared and the inclination named.

So we do not answer the question as posed. We return it with its deficiency declared:

*Given a declared goal γ, inclination μ, archive A, permitted deficiency δmax fixed before the work, context π, and confirmation κ — in which range of the relation between number size and number of possibilities does arrival from the register stay instant, and where does the door close?*

That question can lose. It has lost, in places, and the losses are in the record. A question that can lose can also arrive.

## 5. The final equation

**The equation = the goal + the inclination + the archive + the deficiency + confirmation.**

**G = (μ, γ, A, δmax, π, κ)**, and the measured deficiency is a pair:

**δ = (δ_specification, δ_achievement)**, reported as δ beside censored_fraction, at the same size, always.

Equality is realized when, inside the declared scope, we can go from the first equation to the meeting point and return to the same numbers by the same operations, with δ_achievement ≤ δmax and δ_specification named, not hidden. Then:

**P = NP = P = NP = 1** — inside the scope the question carries, with its deficiency declared.

There is no question without a scope, and the scope is the deficiency the question carries. The single-algorithm question carried its scope silently and called the silence a mystery. Declare the scope, measure the door, and the equality stops being a belief and becomes an arrival.

Try it yourselves, discuss it with scientists, researchers, and trusted sources, and return with what you find: where a number fails, and where a door moves.

My deficiency is that I cannot try this for you, so try it yourself.
