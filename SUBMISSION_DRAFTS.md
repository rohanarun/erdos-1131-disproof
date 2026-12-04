# Submission Drafts (Erdős Problem #1131 — Unconditional Disproof)

*(Fill in live GitHub URL / Zenodo DOI and Lean 4 formalization link once `v1.0.0` is published.)*

---

## 1. Draft PR for `https://github.com/teorth/erdosproblems` (Update `#1131` → `disproved`)

**Title:** `Problem #1131: Unconditional disproof (status: open -> disproved)`

**Body:**
> We unconditionally disprove Erdős Problem #1131 (which asked whether $\min_{-1 \le x_1 < \dots < x_n \le 1} \int_{-1}^1 \sum_{k=1}^n \ell_k(x)^2\, dx = 2 - \frac{1 + o(1)}{n}$ as $n \to \infty$).
>
> **Explicit Node Family:** For every $n \ge 5$, define
> $$\omega_n(x) := (P_n(x) - P_{n-2}(x)) + \frac{1}{9}(P_{n-2}(x) - P_{n-4}(x)) = P_n(x) - \frac{8}{9}P_{n-2}(x) - \frac{1}{9}P_{n-4}(x).$$
>
> **Proof Summary (4 self-contained steps):**
> 1. **Real simple roots in $[-1, 1]$:** $\omega_n(\pm 1) = 0$, and at every zero $y_j$ of $P_{n-1}$, the Legendre three-term recurrence gives $|\frac{1}{9}(P_{n-2}(y_j) - P_{n-4}(y_j)) / (P_n(y_j) - P_{n-2}(y_j))| \le \frac{50}{243} < 1$ for all $n \ge 5$, forcing strict sign alternation and $n - 2$ simple roots in $(-1, 1)$.
> 2. **Exact two-sum identity:** $2 - I(\omega_n) = C_0(n, 1/9) S_0(n) + C_2(n, 1/9) S_2(n)$ with $C_0(n, 1/9) > 0, C_2(n, 1/9) > 0$ for all $n \ge 5$, and $n C_0 \to \frac{184}{81}$, $n C_2 \to \frac{16}{3}$.
> 3. **Darboux uniform asymptotics & Riemann sum:** $\liminf S_0(n) \ge S_0^*(1/9)$ and $\liminf S_2(n) \ge S_2^*(1/9)$.
> 4. **Elementary integration & rational certificate:**
>    $$\liminf_{n \to \infty} n(2 - I(\omega_n)) \ge 3 - \frac{73}{24}\arctan\!\left(\frac{3}{4}\right) \approx 1.042684 > \frac{41047}{40960} > 1.$$
>
> - Preprint (`paper.pdf`), zero-`sorry` Lean 4 formalization (`lean1131/Erdos1131.lean` — 15 theorems, 4 with 0 axioms), and SymPy + 50-digit `mpmath` verifiers: https://github.com/rohanarun/erdos-1131-disproof

---

## 2. Draft Submission for `https://erdosproblemaday.com/submit`

- **Problem Number:** 1131
- **Submission Type:** Complete Resolution — Unconditional Disproof
- **Summary:**
  We unconditionally disprove Erdős Problem #1131 ($2 - \frac{1 + o(1)}{n}$ conjecture for $\min \int_{-1}^1 \sum_{k=1}^n \ell_k(x)^2\, dx$). For every $n \ge 5$, the polynomial $\omega_n(x) = P_n(x) - \frac{8}{9}P_{n-2}(x) - \frac{1}{9}P_{n-4}(x)$ has $n$ distinct real roots in $[-1, 1]$ and satisfies $\liminf_{n \to \infty} n(2 - I(\omega_n)) \ge 3 - \frac{73}{24}\arctan(3/4) \approx 1.042684 > \frac{41047}{40960} > 1$, strictly refuting $2 - \frac{1 + o(1)}{n}$.
- **Links:** https://github.com/rohanarun/erdos-1131-disproof (includes `paper.pdf`, zero-`sorry` Lean 4 formalization, and independent SymPy/50-digit `mpmath` verifiers).
