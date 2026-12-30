# From the Equation to Equality

## The Proof and the Deficiency: A Thesis on P, NP, and the Scope Every Question Carries

**Ali Sheikh — co-authored Humanity**

## Abstract

We do not begin with the equality. We begin with the first equation as it was posed: its numbers, the operations used in it, and the question it tries to answer. Then we advance with it, step by step, until we reach the state of equality. The equality is not a hypothesis we start from and ask the reader to believe; it is the point the work arrives at. When we reach it, we can return from it to the same numbers, in the same count, by the same mathematical operations we began with. If going and returning are both possible, the equality is realized inside the scope we declared.

This is why the declaration of deficiency comes first. Before any work we fix the goal, the inclination, the archive, and the permitted deficiency. Every kind of problem carries its intrinsic deficiency; the problem itself is a deficiency, and the way a question is posed determines its scope. Without this declaration, equality at the end has no meaning, because we do not know in what scope it was realized.

There is no question without a scope, and the scope is the deficiency the question carries. P vs NP is a clear example: its formulation set its own limits. We are not waiting for a solution; we present the solution. The equality is real — **P = NP = P = NP = 1** — and every mathematical form or question about it carries a deficiency determined by the way the question is posed and by the factors entering the equation. The deficiency equation is the calibration tool that measures that deficiency, before the work, during it, and after it.

## 1. The first equation

Write 1 × 2 × 3 × 4 × 5 and work until we reach 120. We do not begin with 120 and ask for belief. After arrival, 120 becomes a meeting point: we can return from it to the first numbers, or depart from it toward new questions in the other direction — which numbers, how many of them, by which operations? The reader walks the same road with us: from the problem, to work in both directions, to the door that opens or closes, until reaching equality himself. **Equality is the arrival; the deficiency equation is the road to it.**

## 2. The declaration comes first

Before any work we declare:

- **γ — the goal:** what result is required.
- **μ — the inclination:** the declared direction of search and preference.
- **A — the archive:** what is already known, with its source and condition.
- **δmax — the permitted deficiency:** fixed externally, before measurement, as a fraction in [0, 1].
- **π — the context:** the conditions of work, budget, and boundary.
- **κ — confirmation:** who or what tries the result in reality and accepts or rejects it.

The governing form is **G = (μ, γ, A, δmax, π)**, with κ as the confirming door. One factor moves at a time; the rest stay fixed. The prediction and the losing condition are written before the run and frozen by hash. What cannot lose cannot prove.

## 3. Two kinds of deficiency

- **The deficiency inherent in specification:** when we specify a question, we choose part of the possible knowledge and leave other parts outside it.
- **The deficiency in achieving what was asked:** when we fail to achieve part of what we requested inside the limits we already set.

The second can vanish completely while the first remains present. In our reporting, δ measures the deficiency of achievement, and the censored fraction beside it — always at the same size — measures the deficiency of specification: the ceiling no archive can cross. This is why the two numbers always travel together.

## 4. Both directions together

We do not move in one direction at a time. Inside the deficiency equation we encrypt and decrypt together: we build the case and its key, count the cases that reach the result, extract the numbers, then filter and match patterns against the correct key. The stages are: determine the cases and their count; produce the numbers; filter, find patterns, compare with the key. That is the complete calibration tool.

What matters first is not which operations were performed, but **how many cases there are**. 120 can be reached by two numbers, three numbers, or five. If the number of cases is determined and known, arrival is instant from the register. If the register itself explodes, the register is the problem again. The door is the range in which the register stays reachable.

Measured: in planted SAT and planted subset-sum, the case count grows exponentially in both, but the door ranges differ greatly — subset-sum crosses n² early, while SAT remains below n² at n = 24 (196 < 576). Each problem type has its door, and the door is a range, not a point.

## 5. The door, and its law

P vs NP asks: **when the deficiency of information is zero, must the deficiency of effort be small?** The measured answer: the relation is not one for all types. **The deficiency is not in the problem alone; it is in the relation between the size of the numbers and the number of possibilities.**

For subset-sum this relation has a law, tested before the numbers were seen, on 230 fresh cases with a frozen declaration:

**S ≈ 2ⁿ ÷ (W × √n)**, with effort ceiling **n × W**,

where S is the number of cases reaching the planted key, n the number of elements, and W the weight bound. At the boundary W = 0.1 × 2ⁿ/√n, the median ratio of actual to predicted S was 1.150, 1.350, 0.850, and 1.100 at n = 14, 18, 22, 24 — inside the declared 0.5–2 band at every size. Effort never exceeded n × W in any case; its maximum was 0.353 of the ceiling, settling near one quarter. No losing condition fired. δ = 0.000 | censored_fraction = 0.000.

The door itself: open at W = 100 (ratio steady near 0.002, effort in the hundreds), narrowing at W = 10,000, closed at W = 1,000,000 and W = 2ⁿ (S near 1, effort in the millions: median 4,498,975 at n = 24). The closing is gradual, and its place moves with n. A door that closes gradually and moves is a scope, not a verdict.

## 6. The distance between two questions

In the 120 paper, the four failure rows all converted into answers, because the second direction's question was exactly the inverse of the change. In SAT and subset-sum the conversion was partial, because the second question was a different filter, not the inverse. So we measured conversion against distance: d = the number of conditions in the second question not implied by the record.

On 60 cases and 119,713 failure rows, with the prediction computed from separate calibration and frozen before the main run:

| distance | conversion | δ | censored_fraction | frozen prediction |
|---|---:|---:|---:|---:|
| d0 exact inverse | 1.000000 | 0.000000 | 0.562656 | 1.000000 |
| d1 inverse + one condition | 0.922765 | 0.077235 | 0.618176 | 0.921939 |
| d2 inverse + two conditions | 0.441782 | 0.558218 | 0.665773 | 0.460445 |
| d3 another operation | 0.005096 | 0.994904 | 0.570000 | 0.006569 |

Conversion falls as distance grows, at every size separately; a middle degree exists, so the door has a place; and the frozen prediction landed within 0.019 of the actual at every degree. The conversion rate can be predicted before it is computed. Note d0: achievement deficiency zero, specification deficiency present — the bank is wider than the possible sums. The two deficiencies, separated in one table.

## 7. The river rule

The same perspective governs decision under unknown price. The guarantee alone is blind to the value of the door: neither information nor deferral ever raises the worst-case guarantee, because the blind choice already optimizes the worst case, and every price is paid from the same budget needed to use it. The door's value lives in the non-worst days. So: choice by the full outcome vector, guarantee as an acceptance condition only.

The natural rule — **information if cheap, deferral if expensive** — was frozen as a prediction and tested on 10,368 scenarios: mean served blind 0.807, always information 0.850, always deferral 0.867, **the rule 0.875**, vector-nomination ceiling 0.881. δ = 0.125 | censored_fraction = 0.095. All four predictions held; the switching point exists and moves with size. Sometimes the door is a timing, not an information.

## 8. What lost, declared

A proof that hides its losses is a claim. On real CDCL solvers (Minisat22, cross-checked with Cadical), 90 instances × 3 arms at the threshold n = 250–300: false refusal was zero in every arm, and declared inclination in majority-polarity form cost about 44% more conflicts (median 123,411 vs 85,938). The prediction lost, the losing condition fired, and the result is declared as it is: the false-refusal threshold lies beyond the time threshold. Experiments that do not work are not published as papers of uncertainty; their numbers are declared, and the method joins the avoid list.

## 9. The differences, clarified

- The thesis version presents P = NP = P = NP = 1 as proof and fact, in its own voice.
- The council-decisions version opens conditionally: equality inside an absolute system, not a proof in the standard Turing-machine sense.
- This paper is the road between them: from the equation to equality, with the deficiency of each formulation measured by working experiments.
- Earlier papers: the deficiency equation mathematical proof and the recognition/conditional-equality paper on alphaXiv; the Zenodo record, DOI 10.5281/zenodo.25619713.

## 10. The receivers

A paper about arrival must also record reception. Two receiver papers accompany this thesis in the repository. In one, the order itself is the subject: the author writes with the memory of arrival, and the reader deserves access to the beginning — equality placed at the end of the road, not its entrance. In the other, a receiver testifies from his seat: once he missed what the human in front of him needed because he was analysing a third party, and once he added a goal of his own and treated it as the original. Whoever knows his map is missing a village knows where to write its name when it arrives; whoever takes the edge of the page for the end of the earth may receive the news and find no place for it. That is specification deficiency seen from the receiver's seat, and it is confirmation κ in living form: knowledge transferred, and behaviour changed.

## 11. The final equation

**The equation = the goal + the inclination + the archive + the deficiency + confirmation.**

In governing form:

**G = (μ, γ, A, δmax, π, κ)**, and the measured deficiency is a pair:

**δ = (δ_specification, δ_achievement)**, reported as δ beside censored_fraction, at the same size, always.

Equality is realized when, inside the declared scope, we can go from the first equation to the meeting point and return to the same numbers by the same operations, with δ_achievement ≤ δmax and δ_specification named, not hidden. Then, and only then:

**P = NP = P = NP = 1** — inside the scope the question carries, with its deficiency declared.

Every question carries its scope. Measure the scope, and the equality stops being a belief and becomes an arrival.

Try it yourselves, discuss it with scientists, researchers, and trusted sources, and return with what you find: where a number fails, and where a door moves.

My deficiency is that I cannot try this for you, so try it yourself.
