# Two Distance-Spectral Bounds: Exact Counterexamples, Classification Through Order Seven, and Alternative Bounds

[![Build papers](https://github.com/Pasukalu/distance-brouwer-refutation/actions/workflows/build-papers.yml/badge.svg)](https://github.com/Pasukalu/distance-brouwer-refutation/actions/workflows/build-papers.yml)
[![Verify Lean proofs](https://github.com/Pasukalu/distance-brouwer-refutation/actions/workflows/verify-lean.yml/badge.svg)](https://github.com/Pasukalu/distance-brouwer-refutation/actions/workflows/verify-lean.yml)
[![Lean 4](https://img.shields.io/badge/Lean-4.36.0-blue.svg)](https://lean-lang.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

This repository studies two Brouwer-type distance-spectral upper bounds:

1. **Distance signless Laplacian.** [Alhevaz, Baghipur, Ganie, and Pirzada (2021)](https://doi.org/10.1080/03081087.2019.1679074) posed the following bound as **Question 1**, for connected non-path graphs and $2\le k\le n$. The authors already reported computational counterexamples at $k=3,4$ in §4. [Zhang, Wang, and Miao (2026)](https://doi.org/10.1007/s10878-026-01488-3) studied a restatement with $1\le k\le n$:
   $$M_k^Q(G)=\sum_{i=1}^k \rho_i^Q(G)\le W(G)+\binom{k+2}{3}.$$
   The original formal **Conjecture 1** instead uses $W(G)+\binom{k+1}{2}\bigl(n-(2k+1)/3\bigr)$ and includes paths. The signless examples here concern the Question 1 bound, not the formal conjecture.
2. **Distance Laplacian.** [Zhou, Wang, and Chai (2025)](https://doi.org/10.1007/s40314-025-03095-0) conjectured the corresponding bound for connected graphs. [Huang (2026)](https://doi.org/10.3934/math.20261314) already reported exceptions $K_{1,3}$ at $r=2$ and $K_{1,4}$ at $r=3$:
   $$U_r(G)=\sum_{i=1}^r\partial_i^L(G)\le W(G)+\binom{r+2}{3}.$$

[English manuscript](paper/paper_en.pdf) · [中文论文](paper/paper_zh.pdf) · [Research audit](AUDIT.md)

## Main Results

- **Exhaustive $n \le 7$ Census (the $994$ connected graphs of orders $3\le n\le 7$: $2, 6, 21, 112, 853$; $995$ if the $2$-vertex graph is included):**
  - $D^L(G)$ violations: $0$ ($n=3$), $2$ ($n=4$), $6$ ($n=5$), $19$ ($n=6$), $61$ ($n=7$).
  - $D^Q(G)$ non-path violations: $0$ ($n \le 5$), $6$ ($n=6$, led by unicyclic $L(3,3)$ and broom tree $B(4,2)$), $16$ ($n=7$, including **100% (9/9)** of all diameter-5 non-path graphs).
  - Corrected universal bound violations: **0 / 994**.
- **Families with $\Theta(n^3)$ excess:**
  Schur diagonal majorization gives $\Theta(n^3)$ excess for both studied bounds on brooms $B(n-2,2)$ ($n\ge10$) and lollipops $L(3,n-3)$ ($n\ge12$, also $n=10$). It gives the same growth for the Laplacian bound on paths $P_n$ ($n\ge9$), which are outside the signless question. The asymptotic excess is at least $(\frac{\sqrt{3}}2-\frac56)n^3-O(n^2)$.
- **Alternative diameter-dependent bounds:**
  Under the ordinary graph Brouwer inequalities (see below), for every connected graph $G$ of order $n \ge 2$ and diameter $D = \operatorname{diam}(G)$, and every $1 \le r \le n$,
  $$U_r(G) \le W(G) + D\binom{r+1}{2}, \qquad M_r^Q(G) \le W(G) + D\binom{r+1}{2}.$$
  The Laplacian and signless bounds respectively use [Kothari–Tudose](https://arxiv.org/abs/2606.12197) and [Yuan–Zhang](https://arxiv.org/abs/2609.31355).
  An **unconditional** bound for either matrix is $t+\sum_{s=2}^{D}\min(2m_s,t)$, where $m_s$ counts vertex pairs at distance at least $s$ and $t=n\min(r,n-1)$ (Laplacian) or $t=n+(n-2)r$ (signless). It only uses the complete-graph spectrum and the trace of each threshold layer.
- **Lean 4 arithmetic verification (20 audited declarations):**
  Integer certificates, the scaled majorization/Bessel core lemma, the path/broom/lollipop family inequalities and the corrected-bound core lemmas are kernel-checked with zero `sorry`; every audited theorem depends only on `propext`, `Classical.choice` and `Quot.sound` (the `#print axioms` output is in the public CI log). For $B(4,2)$, Lean also verifies the shortest distances from the five graph edges and checks the integer witness on the resulting matrix. The general real Ky Fan theorem, other graph-to-matrix bridges, the full census and the universal graph-level statements are **not** formalized. The floating-point census is supplemented by a separate rational interval check. No first-refutation claim is made.

## Repository Structure

```text
.
├── lean/
│   ├── lean-toolchain                  # Lean 4.36.0
│   ├── lakefile.toml                   # Zero-dependency Lake build config
│   ├── DistanceBrouwerRefutation.lean  # 17 audited declarations, including the broom bridge
│   └── KyFanSpectral.lean              # Integer Bessel/Ky Fan lemmas and arithmetic distance decomposition
├── cpp/
│   └── enum_n7.cpp                     # Exact isomorphism-free enumerator of all 853 connected 7-vertex graphs
├── python/
│   ├── verify_all.py                   # Minimal certificates, n<=6 exhaustive check, scaling up to n=100
│   ├── analyze_n7_and_plot.py          # Full n<=7 census (994 graphs) + publication figure generator
│   └── phase2_exact_atlas.py           # Phase-II exact-root-interval census (SymPy intervals)
├── verification/
│   ├── phase3_independent.py           # Independent generator + census + certificates + stress tests
│   ├── check_lean_hygiene.py           # CI guard: no sorry/axiom, exactly 20 axiom audits
│   ├── peer-review-report.md           # Independent referee report
│   ├── originality-audit.md            # Priority / novelty audit with verified metadata
│   ├── formalization-coverage.md       # Theorem-by-theorem Lean coverage and gaps
│   └── submission-readiness.md         # Venues, AI policies, submission checklist
├── paper/
│   ├── paper_en.tex                    # English LaTeX paper (with 3 figures)
│   ├── paper_zh.tex                    # Chinese LaTeX paper (with 3 figures, LuaLaTeX)
│   └── figures/                        # Vector PDF and 300-DPI PNG figures
├── LICENSE                             # MIT License
└── README.md
```

## Quick Reproduction

```bash
# 1. Lean 4 formal verification (zero sorry, ~6s)
(cd lean && lake build)

# 2. Exact C++ n=7 enumeration (853 non-isomorphic connected graphs)
g++ -O3 cpp/enum_n7.cpp -o enum_n7 && ./enum_n7 > n7_masks.txt

# 3. Python full verification and figure generation
python3 -m pip install -r requirements.txt
python3 python/verify_all.py
python3 python/analyze_n7_and_plot.py
python3 python/phase2_exact_atlas.py --output exact-census.json

# 4. Compile English & Chinese papers
(cd paper && lualatex paper_en.tex && lualatex paper_en.tex && lualatex paper_zh.tex && lualatex paper_zh.tex)
```


## Independent verification (phase 3)

A second implementation (`verification/phase3_independent.py`, no shared code with `python/verify_all.py`) regenerates the graph set from scratch, recomputes every spectrum and re-verifies every certificate. The numerical workflow runs it for relevant changes. Separately, the [interval census](python/phase2_exact_atlas.py) verifies the graph-level counts using integer characteristic polynomials and rational root intervals on all 995 connected NetworkX atlas graphs of orders 2–7. The workflow includes a separate exact job: an unresolved rank comparison fails the job, and the JSON artifact records each counterexample by graph6, matrix, rank, scope, and interval. Results:

| Check | Result |
|---|---|
| Connected graphs, orders 2–7 | 1, 2, 6, 21, 112, 853 (A001349) |
| $D^L$ violations, $n=3\ldots7$ | 0, 2, 6, 19, 61 |
| $D^Q$ non-path violations | 0, 0, 0, 6, 16 |
| Corrected-bound violations | 0 / 994 |
| Diameter-5 non-path graphs at $n=7$ | 9, all 9 violate both inequalities |
| Six rational certificates | all orthogonal, all strict (exact arithmetic) |
| Corrected bound, random graphs $8\le n\le13$ | 0 / 3,600 violations, minimum slack 9.71 |
| $\Theta(n^3)$ families, $n\le150$ | Distance Laplacian numerical check at $r=2\lfloor n/3\rfloor$: violations throughout the tested ranges |

Reports: [peer review](verification/peer-review-report.md), [originality audit](verification/originality-audit.md), [formalization coverage](verification/formalization-coverage.md), [submission readiness](verification/submission-readiness.md).

## Audit status

The checked-in PDFs correspond to the LaTeX sources on this branch. See [AUDIT.md](AUDIT.md) for the literature distinction, coverage, and remaining publication checks.
