# Research audit and proof obligations

Updated 2026-12-19 after the scope review. The phase-3 reports linked below document the earlier review. Full details: `verification/peer-review-report.md`, `verification/originality-audit.md`, `verification/formalization-coverage.md`, `verification/submission-readiness.md`.

## Established scope

- Concrete integer Rayleigh certificates give strict counterexamples by the real Ky Fan inequality. All six certificates are verified exactly (orthogonal, strict) by `verification/phase3_independent.py`.
- **Priority (Laplacian side).** Huang (2026), AIMS Math. **11**(10) 33617–33633, DOI `10.3934/math.20261314`, arXiv:2606.06945, already records the exceptions $K_{1,3}$ ($r=2$) and $K_{1,4}$ ($r=3$). No priority is claimed for refuting the distance Laplacian inequality; this work extends that refutation.
- **Scope and priority (signless side).** [Alhevaz et al. (2021), §4](https://www.academia.edu/99033406/Brouwer_type_conjecture_for_the_eigenvalues_of_distance_signless_Laplacian_matrix_of_a_graph) confirms that the authors already reported computational counterexamples to **Question 1** for $k=3,4$. That question concerns $W(G)+\binom{k+2}{3}$ on connected non-path graphs and $2\le k\le n$. Their formal **Conjecture 1** concerns $W(G)+\binom{k+1}{2}\bigl(n-(2k+1)/3\bigr)$ on all connected graphs and $1\le k\le n$. [Zhang, Wang and Miao (2026)](https://doi.org/10.1007/s10878-026-01488-3) restated the Question 1 bound with $1\le k\le n$. This work studies the Question 1 bound; it does not refute the formal conjecture or claim priority for refuting Question 1.
- The original floating-point census is not a proof of spectral classification. The separate rational-interval atlas check covers all 995 connected graphs of orders 2–7, with no unresolved graph-level classifications.
- Paths are outside the domain of the signless inequality.
- Lean verifies the edge-list-to-distance bridge and integer certificate for the six-vertex broom only. The real Ky Fan step and other graph-to-matrix bridges remain paper-level.

## Corrected arithmetic (verified exactly in this phase)

- $L(3,3)$: Rayleigh quotients $10$, $194/9$, $52/5$; total $1888/45>41$ ($W=31$).
- $P_5$: third vector $(1,-1,0,-1,1)$; total $65/2>30$; the previously printed $(1,-2,2,-2,1)$ is not orthogonal to the second vector.
- $B(3,2)$: total $291/10>28$ ($W=18$).
- $B(4,2)$: $646/15>42$ ($W=32$), unchanged.
- Comb on $P_6$: $W=206$, $U_7\approx300.1091677861>290$ (excess $+10.1092$). The previously reported $W=246$, $U_7=376.1092$ were wrong. This is also a counterexample to Theorem~3.2 of the May 2026 AIMS paper (uniform caterpillars, diameter $\ge6$, $1\le r\le n-1$): the comb has $\ell=1$, diameter $7$, and $r=7\le11$.

## Independence and reproduction (phase 3)

- Second implementation, no shared code: graph generation, spectra, certificates, corrected-bound stress test ($0/3600$ violations), $\Theta(n^3)$ families to $n=150$. All census counts reproduce exactly: $D^L$ $0,2,6,19,61$; $D^Q$ non-path $0,0,0,6,16$; $0/994$ corrected violations; $9$ diameter-5 non-path graphs, all violating.
- Lean: `lake build` checks 20 audited declarations; all in $\{\texttt{propext},\texttt{Classical.choice},\texttt{Quot.sound}\}$; no `sorryAx`; hygiene guard added to CI.
- A false alarm in this phase (an initial DFS-based census giving inflated counts) was traced to the reviewer's own code and is recorded in the peer-review report.

## Remaining publication gates

- Before any new release, confirm the revised PDFs and update publication metadata. The existing release was not changed by this revision.
- Author identity, affiliation, ORCID, licence and the final AI disclosure statement: require the human author.
- Record one authenticated MathSciNet/zbMATH search and a "Note added" paragraph before submission.
- The corrected universal bound is conditional on two 2026 arXiv preprints (Kothari–Tudose, arXiv:2606.12197; Yuan–Zhang, arXiv:2609.31355); the separate layer-by-layer upper bounds for both matrices are unconditional.
