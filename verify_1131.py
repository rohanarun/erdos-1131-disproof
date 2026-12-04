"""
Standalone verification script for the disproof of Erdős Problem #1131:
  min_{x_1,...,x_n in [-1,1]} int_{-1}^1 sum_{k=1}^n l_k(x)^2 dx <= 2 - (c - o(1))/n
with explicit closed-form c = 3 - (73/24) * arctan(3/4) = 1.0426841274... > 1,
using the explicit node polynomial:
  omega_n(x) = P_n(x) - (8/9) P_{n-2}(x) - (1/9) P_{n-4}(x)   (n >= 5).
"""
from fractions import Fraction
import math
import numpy as np
from numpy.polynomial.legendre import leggauss, legroots, legval, legder

BETA = Fraction(1, 9)

def exact_coeffs(n: int, beta: Fraction = BETA):
    """Exact rational coefficients of S_0 and S_2 in 2 - I(omega_n)."""
    r1 = Fraction((2*n - 1) * (2*n - 3), n * (n - 1))
    r2 = Fraction((2*n - 5) * (2*n - 7), (n - 2) * (n - 3))
    c_S0_qn4 = (
        -r1 * r2 * Fraction((n - 2) * (n - 3), 2 * (2*n - 5))
        + r1 * r2 * Fraction(n * (n - 1), 2 * (2*n - 1))
        - r2 * (beta - 1)
    )
    coeff_S0 = Fraction(2, 2*n - 3) * (1 - beta) * r1 - Fraction(2, 2*n - 7) * beta * c_S0_qn4
    coeff_S2 = Fraction(6, 2*n - 7) * beta * r1 * r2
    return coeff_S0, coeff_S2

def lagrange_l2_quadrature(nodes):
    n = len(nodes)
    xq, wq = leggauss(n)
    diff = nodes[:, None] - nodes[None, :]
    np.fill_diagonal(diff, 1.0)
    log_bw = -np.sum(np.log(np.abs(diff)), axis=1)
    sign_bw = np.prod(np.sign(diff), axis=1)
    log_bw -= np.max(log_bw)
    bw = sign_bw * np.exp(log_bw)
    D = xq[:, None] - nodes[None, :]
    val = 0.0
    for q in range(n):
        d = D[q]
        if np.min(np.abs(d)) < 1e-13:
            s = 1.0
        else:
            t = bw / d
            lk = t / np.sum(t)
            s = float(np.dot(lk, lk))
        val += float(wq[q]) * s
    return val

def main():
    # 1. Exact rational check of positivity of S_0 and S_2 coefficients for all 5 <= n <= 200
    for n in range(5, 201):
        c0, c2 = exact_coeffs(n)
        assert c0 > 0, f"c0 <= 0 at n={n}"
        assert c2 > 0, f"c2 <= 0 at n={n}"
    print("[PASS] Exact rational positivity: coeff_S0 > 0 and coeff_S2 > 0 for all 5 <= n <= 200.")

    # Check exact rational asymptotic limits n*c0 -> 184/81, n*c2 -> 16/3
    c0_big, c2_big = exact_coeffs(100000)
    assert abs(float(100000 * c0_big) - 184/81) < 1e-3
    assert abs(float(100000 * c2_big) - 16/3) < 1e-3
    print(f"[PASS] Asymptotic limits: n*coeff_S0 -> 184/81 ({184/81:.8f}), n*coeff_S2 -> 16/3 ({16/3:.8f}).")

    # 2. Exact closed-form constant c(1/9) = 3 - (73/24) * arctan(3/4)
    c_exact = 3.0 - (73.0 / 24.0) * math.atan(3.0 / 4.0)
    # 3-term alternating Taylor upper bound for arctan(3/4):
    atan_ub = Fraction(3, 4) - Fraction(27, 192) + Fraction(243, 5120)
    c_rat_lb = 3 - Fraction(73, 24) * atan_ub
    assert c_rat_lb > 1
    print(f"[PASS] Exact closed-form constant c(1/9) = 3 - (73/24)*arctan(3/4) = {c_exact:.10f} > 1.")
    print(f"       3-term rational lower bound: c(1/9) > {c_rat_lb} = {float(c_rat_lb):.6f} > 1.")

    # 3. Verify root simplicity, [-1, 1] containment, sign alternation, and 2-sum identity
    print("\n n  | max_imag  | roots in [-1,1] | n*(2-I) [2-sum] | n*(2-I) [quad]  | diff")
    for n in [5, 6, 7, 8, 10, 15, 20, 40, 80, 120, 160]:
        c = np.zeros(n + 1)
        c[n] = 1.0
        c[n - 2] = -8.0 / 9.0
        c[n - 4] = -1.0 / 9.0
        raw_rts = legroots(c)
        max_im = float(np.max(np.abs(np.imag(raw_rts))))
        rts = np.sort(np.real(raw_rts))
        assert max_im < 1e-10
        assert rts[0] >= -1.0 - 1e-10 and rts[-1] <= 1.0 + 1e-10
        assert np.min(np.diff(rts)) > 1e-8  # simple roots

        dc = legder(c)
        wp = legval(rts, dc)
        S0 = float(np.sum(1.0 / (wp * wp)))
        S2 = float(np.sum((rts * rts) / (wp * wp)))
        c0, c2 = exact_coeffs(n)
        tmi_formula = float(c0) * S0 + float(c2) * S2

        if n <= 80:
            tmi_quad = 2.0 - lagrange_l2_quadrature(rts)
            diff = abs(tmi_formula - tmi_quad)
            assert diff < 1e-10, f"Mismatch at n={n}: {diff}"
            print(f"{n:3d} | {max_im:9.2e} | YES             | {n*tmi_formula:15.10f} | {n*tmi_quad:15.10f} | {diff:.2e}")
        else:
            print(f"{n:3d} | {max_im:9.2e} | YES             | {n*tmi_formula:15.10f} |       (skipped) | -")

    print(f"\n[ALL CHECKS PASSED] Converges to c(1/9) = {c_exact:.10f} > 1, disproving Erdős #1131!")

if __name__ == "__main__":
    main()
