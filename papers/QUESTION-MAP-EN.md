# The Counter-Paper
## A Map of the Question's Scopes: Where Does the Difficulty Go When We Change the Formulation?

*Ali Sheikh — co-authored Humanity*

> "Is there a single algorithm A and a fixed constant k such that, for every Boolean formula F in CNF of size m bits, A decides whether F is satisfiable in at most m^k steps?"

## Introduction: six choices, six scopes

This paper does not aim to prove the classical question wrong. It aims to walk each of its scopes and see where the difficulty goes.

The question above looks like one question. It is six choices. A *single* algorithm. A *fixed* exponent. *Every* formula. Size measured in *bits*. *Decides*, yes or no. Counted in *steps*. Each choice draws a boundary: it brings some of the possible knowledge inside and leaves the rest outside. In our language, each choice is a scope, and each scope carries the deficiency the question bears.

None of this is new to complexity theory. For each choice, the field already built the neighbouring scope — the version of the question that brings back what the choice left out — and studied where the difficulty went. What has not been drawn is the map: the six neighbours side by side, read as one picture. That is this paper. Six sections, one per word, each in the same form: the word; what it left out; the version that brought it in, its branch, its authors, its date; where the difficulty went; and where our measurements sit, when they have a place in that section.

| The word | The branch | Where the difficulty went |
|---|---|---|
| a single algorithm | P/poly | still open |
| a fixed exponent | parameterized complexity | it splits, door by door |
| every formula | average-case complexity | some easy, some hard |
| size in bits | weak / strong NP-hardness | it depends on the size of the numbers |
| decides | self-reducibility | no transfer |
| steps | #P | counting is harder |

## 1. "A single algorithm"

**What it left out.** The archive. One algorithm, written once, meeting every formula with nothing carried from before: no advice per size, no table built in advance, no memory of earlier cases. The classical question forbids the solver a past.

**The version that brought it in.** P/poly: a family of circuits, one per input length, of polynomial size, with no requirement that anyone can build them. The archive is allowed to exist; only its size is bounded. Karp and Lipton, 1980: if NP sits inside P/poly, the polynomial hierarchy collapses to its second level.

**Where the difficulty went.** Still open. Nobody knows whether SAT has polynomial-size circuits. But the price of yes is known: a collapse almost nobody expects. So the difficulty did not vanish when the archive was allowed in; it moved, from "find the algorithm" to "pay for the archive's existence with the hierarchy." The deficiency moved.

**Our measurements.** In our two-directions experiment, building the archive of cases and filtering it against the key was measured directly: the number of cases S grew exponentially in both problem types tested, so the archive itself is the difficulty, exactly as this row of the map says. And on real solvers, a declared inclination given as initial phases did not reduce false refusals — there were none at the budget tested — and cost about 44% more conflicts. A past, handed to the solver in that form, was not free.

## 2. "A fixed constant k"

**What it left out.** Structure. One exponent for everything flattens every problem type into the same shape: it cannot say "easy when this feature is small, hard when it grows," because the bound has no place to write the feature.

**The version that brought it in.** Parameterized complexity: time f(k)·n^c, where the explosion is confined to a chosen parameter k and the exponent of n stays fixed. Downey and Fellows, foundational papers 1995. Vertex cover is tractable this way; clique, parameterized by its size, is W[1]-complete — believed intractable in the same sense.

**Where the difficulty went.** It splits, door by door. Some problems open when the right parameter is small; others stay shut under every parameter tried. The single exponent hid a landscape; the parameter draws it.

**Our measurements.** The subset-sum door is one such door, measured in section 7 below: open at small weights, closing gradually as the weights grow, the closing point moving with n. A landscape, not a wall.

## 3. "For every formula"

**What it left out.** The distribution. "Every" means the worst formula decides the answer for all of them. Which formulas actually arrive, and how often, is left outside.

**The version that brought it in.** Average-case complexity: a problem paired with a distribution over its instances, easiness measured on average. Leonid Levin, 1986, defining average-case completeness and giving a complete problem for distNP, the average-case analogue of NP.

**Where the difficulty went.** Some easy, some hard. Random 3-SAT is easy far from the threshold ratio and hard near it; the worst case and the typical case are different countries, and the map between them is itself a research field. "Every" had hidden the terrain inside the quantifier.

**Our measurements.** Our calibration on random 3-SAT at ratio 4.26 found the threshold region by measurement: trivial at n ≤ 150, median seconds at n = 250–300. The difficulty lives in a region of the distribution, not everywhere in it.

## 4. "Of size m bits"

**What it left out.** The magnitude of the numbers. Measuring size in bits says a number W costs log W. Whether W itself is small or astronomical is compressed away.

**The version that brought it in.** Weak and strong NP-hardness. Garey and Johnson, 1978: a problem is strongly NP-hard if it stays hard even when all its numbers are bounded by a polynomial in the input length; weakly NP-hard problems, like subset-sum and knapsack, admit pseudo-polynomial algorithms — polynomial in the magnitudes.

**Where the difficulty went.** It depends on the size of the numbers. The same problem is easy with small numbers and hard with large ones, and the boundary is a relation between number size and number of possibilities. The deficiency is not in the problem alone; it is in that relation.

**Our measurements.** This is the row our door law measures; see section 7.

## 5. "Decides"

**What it left out.** The witness. The question asks for yes or no, not for the satisfying assignment itself. Finding, as opposed to deciding, is left outside.

**The version that brought it in.** Self-reducibility: for SAT, fix variables one at a time, asking the decision question each time; at most n+1 calls build a full assignment. Schnorr introduced the notion in 1976; for NP-complete problems, search and decision are polynomially equivalent.

**Where the difficulty went.** Nowhere. This is the one word whose neighbour costs nothing: deciding and finding are the same difficulty, transferred whole. On the map, this row is flat — and its flatness is information. Not every choice hides difficulty; this one does not, and we can prove it.

**Our measurements.** None needed; the transfer is a theorem. We note only that our experiments always planted the key and asked both directions together, which is this row made into a method.

## 6. "In at most m^k steps"

**What it left out.** The count. Steps measure the cost of one answer. How many answers there are — how many assignments satisfy, how many cases reach the result — is not asked.

**The version that brought it in.** #P: counting the accepting paths, the satisfying assignments, the perfect matchings. Leslie Valiant, 1979, introducing #P and proving the permanent #P-complete — counting matchings is as hard as any counting problem, while finding one matching is easy.

**Where the difficulty went.** Counting is harder. Decision can be easy where counting is complete for its class. The steps bound had hidden a second quantity, the number of cases, whose growth is its own difficulty.

**Our measurements.** Counting cases is exactly what our two-directions experiment did: S, the number of subsets reaching the planted target, grew exponentially, with a growth rate per variable of 0.34 for planted SAT and 0.94 for subset-sum at the sizes tested. The count has a scope of its own, different per problem type.

## 7. The door law on the map

Subset-sum sits in row four of the table, exactly. Theory says in words: weakly NP-hard, easy when the numbers are small, hard when they are large. We measured where the boundary is.

With weights drawn from 1 to W, planted target, full counting by dynamic programming, the number of solutions follows

**S ≈ 2^n / (W · √n)**

and the effort — distinct sums the DP visits — never exceeded the ceiling **n · W**, settling near a quarter of it. The law was declared and frozen before the run, then tested on fresh seeds: at the boundary W = 0.1 · 2^n/√n, the median ratio of actual to predicted S was 1.15, 1.35, 0.85, 1.10 at n = 14, 18, 22, 24 — inside the declared band 0.5–2 at every size. At W = 100 the door is open, effort in the hundreds; at W = 1,000,000 and W = 2^n it is closed, S near 1, effort in the millions, median 4,498,975 at n = 24. The closing is gradual, and its place moves with n.

This is what a measurement adds to a map row: not a new claim, but the boundary's address. The theory said the difficulty depends on the size of the numbers; the law says by how much, and the prediction survived being frozen before the numbers were seen.

## 8. The seventh scope

Six scopes were drawn by changing one word of the classical question at a time. Ours is drawn differently: the question written inside its own scope, declared before the work.

**Goal:** measure where the difficulty goes when the formulation changes, and reach equality by the road, not by demand. **Inclination:** both directions together — build the case and open it in the same movement; count cases, not only steps. **Archive:** the six neighbouring scopes above, and our experiments with their frozen declarations. **Deficiency:** declared in advance, in two kinds — the deficiency of specification, what the formulation leaves outside, and the deficiency of achievement, what we fail to reach inside the boundaries we set. The second can vanish while the first remains.

That this scope can be measured, and predicted, is shown by the question-distance experiment. Failure rows from one question were kept, not erased, and asked to answer a second question at four distances from the exact inverse. Conversion fell with distance — 1.000, 0.923, 0.442, 0.005 — and the values were predicted from calibration alone, before the main run, to within 0.019. A scope whose deficiency can be predicted before it is measured is a working instrument, not a metaphor.

The final equation, as we now write it:

**Equation = Goal + Inclination + Archive + Deficiency + Confirmation**, with δ a pair: (specification, achievement).

## Conclusion

The map proves one sentence: **the deficiency is not removed; it moves.** Allow the archive and it moves into the hierarchy. Allow a parameter and it splits door by door. Allow a distribution and it gathers in a region. Count the numbers' magnitude and it becomes a relation with a measurable boundary. Ask for the witness and — alone — it does not move at all. Ask for the count and it grows. The classical question is one scope among these, not the world. We do not need to call it wrong; the map shows it, one row of seven.

Equality is real. Each formulation of the question about it carries its deficiency, set by the formulation itself and the factors admitted into the equation. There is no question without a scope, and the scope is the deficiency the question bears.

## Reservations

This paper does not claim to have solved the original question. It claims to have mapped its scopes. The six branches are established theory, cited to their founders; the readings of them as scopes are ours. Our measurements are declared-operation measurements on generated instances at the sizes stated, with frozen declarations and rerunnable scripts in the accompanying repository; they are not classical proofs, and the door law is an empirical law at n ≤ 44, not a theorem. The seventh scope's instrument predicted one experiment's conversions within its declared band; one experiment is a beginning, not a law. Try it, discuss it with researchers you trust, and return with what you find.

My deficiency is that I cannot try this for you; try it yourself.
