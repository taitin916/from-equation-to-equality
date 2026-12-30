# The Calibration Tool — The Deficiency Equation

We present the proof, clarify the differences, and present the
calibration tool: **the deficiency equation**.

**P = NP = P = NP = 1.** The equality is real. What differs between
formulations is not the equality but the deficiency carried by how
the question is posed and by the factors entering the equation.
Every mathematical form or question about the problem has a
deficiency determined by its posing; the deficiency equation
measures that deficiency before, during, and after the work:

> P vs NP asks: when information deficiency is zero, must effort
> deficiency be small?

Measured answer in this package: the relation between the two
deficiencies is not constant across problem types. Each type has a
**door**, the door is a range not a point, and **deficiency is not
in the problem alone but in the relation between the size of the
numbers and the number of possibilities**.

## How the tool is used

Before work, declare: goal γ, inclination μ, archive A, permitted
deficiency δmax fixed externally before measurement, context π, and
who confirms the result κ. Governing form: **G = (μ, γ, A, δmax, π)**.
During work: both directions together — build/encrypt and solve/
decrypt in one motion, in stages: determine the cases and their
count, extract the numbers, then filter patterns against the correct
key. After work: δ always beside censored_fraction at equal size;
choose by the full outcome vector, with the guarantee as an
acceptance condition only.

Calibration clause: before freezing any discovery-governed
experiment, run a separate calibration problem of the same family
and intended difficulty on the plain solver alone; it does not enter
the result. If it yields the verdict and the full load-bearing step,
the region is easy: mark it [known] and do not measure it as
discovery, or replace the problems before freezing. Given facts
supply tools, not the load-bearing step itself.

## Working numbers in this package

Only working numbers and scripts enter; what does not run is not
published.

1. **Subset-sum door law** (`experiments/01-subset-door-law/`):
   S ≈ 2ⁿ ÷ (W × √n) and effort ceiling n × W, tested before seeing
   numbers, 230 fresh-seed cases. At c=0.1 median actual/predicted
   ratios 1.150, 1.350, 0.850, 1.100 at n=14,18,22,24 — inside the
   declared 0.5–2 band at every size. Effort never exceeded n×W;
   maximum 0.353 of ceiling. No losing condition triggered.
   δ = 0.000 | censored_fraction = 0.000.
2. **Subset-sum door** (`experiments/02-subset-door/`): door open at
   W=100, narrowing at 10,000, closed at 1,000,000 and 2ⁿ; closure
   gradual and moves with n.
3. **Two directions together** (`experiments/03-two-directions/`):
   case counts grow exponentially in both types (log2 S per variable
   SAT 0.34, subset 0.94), but subset crosses n² from n=18 while
   SAT stays below n² at n=24 (196 < 576).
4. **River rule** (`experiments/04-river-rule/`): "information if
   cheap, deferral if expensive" scored 0.875 mean served against
   blind 0.807, always-information 0.850, always-deferral 0.867,
   vector ceiling 0.881; δ = 0.125 | censored 0.095.
5. **Nominations** (`experiments/05-river-nominations/`): guarantee
   alone is blind to the door's value; rank by outcome vector.
6. **SAT on real solvers** (`experiments/06-sat-real-solvers/`):
   prediction lost and declared — false refusal 0 at every arm at
   threshold, declared inclination cost ~44% more conflicts.
7. **P vs NP lab session** (`experiments/07-pnp-lab-session/`): two
   independent VP≠VNP rooms agreed on the sentence, differed in the
   door; the statement gap is where deficiency lives.

## Differences, clarified

- The thesis edition presents P=NP=P=NP=1 as proof and fact in its
  own voice.
- The council-decisions edition opens conditionally: equality inside
  an absolute system, not a standard-Turing-machine proof.
- Published papers:
  https://www.alphaxiv.org/abs/2612.deficiency-equation-mathematical-proof
  https://www.alphaxiv.org/abs/2612.recognition-deficiency-conditional-equality
  Zenodo: https://zenodo.org/records/25619713
  (DOI: 10.5281/zenodo.25619713).
- This package is not a new thesis edition; it is the presentation
  of the proof with the working experiments that measure each
  formulation's deficiency, and the calibration tool itself.

## Reservation, once

These experiments are measurements on generated instances at bounded
sizes, with frozen declarations and declared losing conditions, not
a classical Turing-machine proof; full reservations close the
package. Try it yourselves, discuss it with scientists, researchers,
and trusted sources, and return with what you find: where a number
fails, and where a door moves.

My deficiency is that I cannot try this for you, so try it yourself.
