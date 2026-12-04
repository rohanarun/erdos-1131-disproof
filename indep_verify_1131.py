#!/usr/bin/env python3
"""
Completely independent adversarial verification of the unconditional disproof
of Erdős Problem #1131 (work/obscure/solution_1131.md).
Uses SymPy exact symbolic algebra + 50-digit mpmath arithmetic (zero code shared
with verify_1131.py!).
"""
import sympy as sp
import mpmath as mp

mp.mp.dps = 50

def verify_symbolic_identities():
    n, beta, u, y = sp.symbols('n beta u y', real=True)

    # 1. Verify Step 1 algebraic inequality:
    # 25(2n^2 - 7n + 3) - 18(2n^2 - 5n) == (n - 5)(14n - 15)
    diff_step1 = sp.expand(25*(2*n**2 - 7*n + 3) - 18*(2*n**2 - 5*n) - (n - 5)*(14*n - 15))
    assert diff_step1 == 0, f"Step 1 factorization failed: {diff_step1}"

    # 2. Verify Step 2 exact C0(n, beta) and C2(n, beta) directly from r1, r2 and eq (1)
    r1 = (2*n - 1)*(2*n - 3)/(n*(n - 1))
    r2 = (2*n - 5)*(2*n - 7)/((n - 2)*(n - 3))
    q_n2_S0 = -r1
    q_n4_S0 = -r1*r2*(n - 2)*(n - 3)/(2*(2*n - 5)) + r1*r2*n*(n - 1)/(2*(2*n - 1)) - r2*(beta - 1)
    q_n4_S2 = -3*r1*r2

    C0_derived = sp.simplify(2*(beta - 1)/(2*n - 3) * q_n2_S0 - 2*beta/(2*n - 7) * q_n4_S0)
    C2_derived = sp.simplify(-2*beta/(2*n - 7) * q_n4_S2)

    C0_paper = (2*(1 - beta)*(2*n - 1) + beta*(2*n - 1)*(2*n - 3))/(n*(n - 1)) \
             - (beta*(2*n - 3)*(2*n - 5) + 2*beta*(1 - beta)*(2*n - 5))/((n - 2)*(n - 3))
    C2_paper = 6*beta*(2*n - 1)*(2*n - 3)*(2*n - 5)/(n*(n - 1)*(n - 2)*(n - 3))

    assert sp.simplify(C0_derived - C0_paper) == 0, f"C0 mismatch: {sp.simplify(C0_derived - C0_paper)}"
    assert sp.simplify(C2_derived - C2_paper) == 0, f"C2 mismatch: {sp.simplify(C2_derived - C2_paper)}"

    # Verify Corollary 2.2 limits
    lim_C0 = sp.limit(n * C0_paper, n, sp.oo)
    lim_C2 = sp.limit(n * C2_paper, n, sp.oo)
    assert sp.simplify(lim_C0 - (4 - 16*beta + 4*beta**2)) == 0
    assert sp.simplify(lim_C2 - 48*beta) == 0
    assert lim_C0.subs(beta, sp.Rational(1, 9)) == sp.Rational(184, 81)
    assert lim_C2.subs(beta, sp.Rational(1, 9)) == sp.Rational(16, 3)

    # Check C0(n, 1/9) > 0 for all n >= 5 (by rational numerator polynomial)
    num_C0, den_C0 = sp.fraction(sp.together(C0_paper.subs(beta, sp.Rational(1, 9))))
    # Substitute n = m + 5 (m >= 0) and check all coefficients positive!
    m = sp.Symbol('m', positive=True)
    poly_m = sp.Poly(sp.expand(num_C0.subs(n, m + 5)), m)
    assert all(c > 0 for c in poly_m.all_coeffs()), f"C0(m+5) coeffs not all positive: {poly_m.all_coeffs()}"
    print(f"[PASS] Symbolic Step 1 & Step 2 verified; C0(m+5, 1/9) numerator coeffs all > 0: {poly_m.all_coeffs()}")

    # 3. Verify Step 4 exact integrals and rational certificate > 1
    b_val = sp.Rational(1, 9)
    S0_star = sp.Rational(1, 4) * sp.integrate(1 / ((1 - b_val)**2 + 4*b_val*u**2), (u, 0, 1))
    S2_star = sp.Rational(1, 4) * sp.integrate(u**2 / ((1 - b_val)**2 + 4*b_val*u**2), (u, 0, 1))
    c_val = sp.simplify(sp.Rational(184, 81) * S0_star + sp.Rational(16, 3) * S2_star)
    c_paper = 3 - sp.Rational(73, 24) * sp.atan(sp.Rational(3, 4))
    assert sp.simplify(c_val - c_paper) == 0, f"c(1/9) mismatch: {c_val} vs {c_paper}"

    # Verify Maclaurin rational bound
    mac = sp.Rational(3, 4) - sp.Rational(1, 3)*sp.Rational(3, 4)**3 + sp.Rational(1, 5)*sp.Rational(3, 4)**5
    assert mac == sp.Rational(3363, 5120)
    rat_lb = 3 - sp.Rational(73, 24) * mac
    assert rat_lb == sp.Rational(41047, 40960)
    assert rat_lb > 1
    print(f"[PASS] Symbolic Step 4 verified: c(1/9) = {c_paper} = {float(c_paper.evalf()):.12f} > 41047/40960 = {float(rat_lb):.12f} > 1")

def verify_exact_poly_integration():
    """Verify Lemma 2.1 directly by EXACT symbolic polynomial integration of sum l_k(x)^2 for n=5,6,7!"""
    x = sp.Symbol('x')
    for n in (5, 6, 7):
        omega = sp.legendre(n, x) - sp.Rational(8, 9)*sp.legendre(n - 2, x) - sp.Rational(1, 9)*sp.legendre(n - 4, x)
        # Verify omega(-1) == 0 and omega(1) == 0
        assert omega.subs(x, 1) == 0 and omega.subs(x, -1) == 0
        # Compute 50-digit roots of omega
        poly = sp.Poly(sp.expand(omega), x)
        coeffs = [mp.mpf(str(sp.N(c, 55))) for c in poly.all_coeffs()]
        roots = sorted([r.real for r in mp.polyroots(coeffs, maxsteps=200) if abs(r.imag) < mp.mpf('1e-35')])
        assert len(roots) == n, f"Expected {n} real roots, got {len(roots)}"
        assert abs(roots[0] + 1) < mp.mpf('1e-40') and abs(roots[-1] - 1) < mp.mpf('1e-40')
        # Verify strict distinctness in [-1, 1]
        for i in range(n - 1):
            assert roots[i + 1] - roots[i] > mp.mpf('1e-5')

        # Compute I(x_1..x_n) directly by integrating sum l_k(x)^2 via mpmath.quad (or exact Lagrange poly coeffs!)
        # Even better: expand sum l_k(x)^2 as a degree-(2n-2) polynomial in x and integrate term-by-term!
        # Poly multiplication in mpmath:
        def poly_mul(p, q):
            res = [mp.mpf(0)] * (len(p) + len(q) - 1)
            for i, a in enumerate(p):
                for j, b in enumerate(q):
                    res[i + j] += a * b
            return res

        total_poly = [mp.mpf(0)] * (2 * n - 1)
        for k in range(n):
            lk = [mp.mpf(1)]
            denom = mp.mpf(1)
            for j in range(n):
                if j == k:
                    continue
                lk = poly_mul(lk, [-roots[j], mp.mpf(1)])  # (x - x_j)
                denom *= (roots[k] - roots[j])
            lk = [c / denom for c in lk]
            lk2 = poly_mul(lk, lk)
            for idx, c in enumerate(lk2):
                total_poly[idx] += c

        # Integrate total_poly from -1 to 1: sum_{even idx} 2 * c / (idx + 1)
        I_exact = sum(mp.mpf(2) * total_poly[idx] / (idx + 1) for idx in range(0, len(total_poly), 2))
        lhs = mp.mpf(2) - I_exact

        # Compute Lemma 2.1 RHS
        domega = sp.diff(omega, x)
        dpoly = sp.Poly(sp.expand(domega), x)
        dcoeffs = [mp.mpf(str(sp.N(c, 55))) for c in dpoly.all_coeffs()]
        def eval_p(cs, val):
            acc = mp.mpf(0)
            for c in cs:
                acc = acc * val + c
            return acc

        S0 = sum(mp.mpf(1) / (eval_p(dcoeffs, r) ** 2) for r in roots)
        S2 = sum((r ** 2) / (eval_p(dcoeffs, r) ** 2) for r in roots)
        b = mp.mpf(1) / 9
        C0 = (2*(1-b)*(2*n-1) + b*(2*n-1)*(2*n-3))/(n*(n-1)) \
           - (b*(2*n-3)*(2*n-5) + 2*b*(1-b)*(2*n-5))/((n-2)*(n-3))
        C2 = 6*b*(2*n-1)*(2*n-3)*(2*n-5)/(n*(n-1)*(n-2)*(n-3))
        rhs = C0 * S0 + C2 * S2
        err = abs(lhs - rhs)
        assert err < mp.mpf('1e-40'), f"Lemma 2.1 mismatch at n={n}: err={err}"
        print(f"[PASS] n={n}: 50-digit direct Lagrange integration vs Lemma 2.1 agrees to {mp.nstr(err, 4)}; n*(2-I) = {mp.nstr(n*lhs, 12)}")

if __name__ == "__main__":
    verify_symbolic_identities()
    verify_exact_poly_integration()
    print("ALL INDEPENDENT #1131 VERIFICATION CHECKS PASSED!")
