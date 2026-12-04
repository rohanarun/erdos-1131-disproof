# Independent Elementary Disproof of Erdős Problem #1131

> **Priority & Literature Note (Dec 2026):** Contemporaneous with this work, **Karam Gill, Bryan Bu, and Hyunjun Yi** (*"Sharp Asymptotics for an Extremal Problem of Erdős on Lagrange Interpolation"*, [`arXiv:2612.04889`](https://arxiv.org/abs/2612.04889), Dec 2026) resolved Erdős Problem #1131 sharply, proving $\min I_n = 2 - \frac{c_* + o(1)}{n}$ with the exact optimal constant $c_* = \frac{\Gamma(1/4)^4}{16\pi^2} \approx 1.09422$ and $\min I_n > 2 - \frac{5}{n}$ for all $n \ge 3$. We do **not** claim priority over `arXiv:2612.04889`; this repository provides an independent, self-contained elementary 4-step disproof of the $2 - \frac{1+o(1)}{n}$ conjecture via the explicit 3-term Legendre perturbation $\omega_n = P_n - \frac{8}{9}P_{n-2} - \frac{1}{9}P_{n-4}$, together with a 15-theorem zero-`sorry` Lean 4 formalization of its algebraic/rational core and independent symbolic/50-digit verifiers.

This release package (`v1.0.1`) contains the manuscript (`paper.tex` / `paper.pdf`), Lean 4 formalization, and independent verification scripts for **Erdős Problem #1131** ([erdosproblems.com/1131](https://www.erdosproblems.com/1131), Erdős–Szabados–Varma–Vértesi 1994).

## Main Theorem (OPEN → DISPROVED)

For $n$ distinct nodes $-1 \le x_1 < \dots < x_n \le 1$ with Lagrange fundamental polynomials $\ell_k(x)$, let
$$I(x_1, \dots, x_n) := \int_{-1}^{1} \sum_{k=1}^{n} \ell_k(x)^2 \, dx.$$
Erdős Problem #1131 asked whether $\min_{-1 \le x_1 < \dots < x_n \le 1} I(x_1, \dots, x_n) = 2 - \frac{1 + o(1)}{n}$ as $n \to \infty$.

> **Theorem.** For every $n \ge 5$, let $\omega_n(x) := P_n(x) - \frac{8}{9} P_{n-2}(x) - \frac{1}{9} P_{n-4}(x)$, where $P_m$ is the $m$-th Legendre polynomial. Then:
> 1. $\omega_n(x)$ has $n$ distinct real roots $-1 = x_1 < x_2 < \dots < x_n = 1$ in $[-1, 1]$.
> 2. At these nodes,
>    $$\liminf_{n \to \infty} n\bigl(2 - I(x_1, \dots, x_n)\bigr) \;\ge\; 3 - \frac{73}{24}\arctan\!\left(\frac{3}{4}\right) \;\approx\; 1.0426841274 \;>\; \frac{41047}{40960} \;>\; 1.$$
> In particular, $\min I(x_1, \dots, x_n) \le 2 - \frac{41047}{40960\, n}$ for all sufficiently large $n$, unconditionally disproving $2 - \frac{1 + o(1)}{n}$.

## Contents

- `paper.tex` / `paper.pdf` — Complete, self-contained 4-step proof and compiled PDF.
- `lean1131/` (`Erdos1131.lean`, `lakefile.toml`) — Pure Lean 4.37.0-rc1 formalization (255 lines, zero external deps, 0 errors, 0 warnings, 0 `sorry`, 0 custom axioms): certifies all **15** algebraic & rational theorems of Steps 1, 2, and 4 (4 theorems with **0 axioms** via pure kernel `decide`, 11 with standard `[propext, Classical.choice, Quot.sound]`).
- `verify_1131.py` — Standalone verification script checking rational positivity ($n \le 200$), Gauss–Legendre agreement ($\le 2.6 \times 10^{-15}$ up to $n = 80$), and convergence to $c(1/9) = 1.0426841274 > 1$.
- `indep_verify_1131.py` — Independent from-scratch SymPy + 50-digit `mpmath` verifier confirming all symbolic identities and direct polynomial integration agreement to $\le 1.8 \times 10^{-49}$.
- `CITATION.cff` / `.zenodo.json` — Citation and Zenodo deposit metadata.
- `SUBMISSION_DRAFTS.md` — Ready-to-paste PR for `teorth/erdosproblems` (`status: disproved`) and submission text for `erdosproblemaday.com/submit`.

## Reproducing

```bash
tectonic paper.tex
lean lean1131/Erdos1131.lean
python3 verify_1131.py
python3 indep_verify_1131.py
```
