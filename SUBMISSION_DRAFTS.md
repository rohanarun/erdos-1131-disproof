# Submission / Attribution Notes (Erdős Problem #1131 — v1.0.1)

> **IMPORTANT:** Do **NOT** submit a "first disproof" PR to `teorth/erdosproblems` or `erdosproblemaday.com` claiming priority!
> **Karam Gill, Bryan Bu, and Hyunjun Yi** (*"Sharp Asymptotics for an Extremal Problem of Erdős on Lagrange Interpolation"*, `arXiv:2612.04889`, Dec 2026) already resolved Erdős Problem #1131 sharply with the exact optimal constant $c_* = \frac{\Gamma(1/4)^4}{16\pi^2} \approx 1.09422$ and finite-$n$ lower bound $\min I_n > 2 - \frac{5}{n}$.

If commenting on `teorth/erdosproblems` (#1131) or the Erdős Problems Forum, credit `arXiv:2612.04889` as the primary resolution and share this repository strictly as a **supplementary independent elementary 4-step disproof** via $\omega_n = P_n - \frac{8}{9}P_{n-2} - \frac{1}{9}P_{n-4}$ with a 15-theorem zero-`sorry` Lean 4 formalization of its algebraic/rational core:
- https://github.com/rohanarun/erdos-1131-disproof
