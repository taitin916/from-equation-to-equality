# Circle 7 — The Candidate Algorithm, Closed

Does one frozen algorithm, with a declared exponent, stand before the hardest known cases its author did not choose? This circle puts the whole method before Cook's formulation directly.

| Step | Experiment | Frozen prediction | Outcome |
|---|---|---|---|
| 1 | 19-circle7-candidate | steps ≤ m³, and log-log slope not increasing | bound held; slope lost, declared, in both families |

**What closed.** One frozen code, two kernels (DPLL for SAT, meet-in-the-middle with a hash archive for subset-sum), one step counter, declared exponent k = 3, size m in bits. Cases not chosen by the author: unplanted random 3-SAT at α = 4.26, n in {40, 55, 70, 85, 100}; subset-sum at the door W = 2ⁿ ÷ √n, n in {24, 30, 36, 42}. Steps never exceeded m³ in 140 cases — which proves nothing, because the question says "however large", as written before the run. The slope lost: last interval against first, SAT 5.017 against 4.985, subset-sum 6.871 against 4.518 and strictly increasing, above the declared exponent 3 from the first interval in both families. Every yes carries its verified solution; every no was re-decided by a second independent DPLL.

δ 0.0000 beside censored_fraction 0.0000. Rerun identical. The candidate stands in "not recommended" as it is. Reservations last in the experiment folder.
