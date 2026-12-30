#!/usr/bin/env python3
"""Exact rational polynomial verification over Q[p, D, s] / (s^2 - D^2 - 2 D p^2)
and Q[p, D, k, s] / (s^2 - D^2 - k^2 p^2) for the Lemma 2.2 and Lemma 5.1 algebraic
identities, plus sampled rational checks of the scalar compression bound, log
derivative quotient, and curvature cancellation.

Zero SciPy or external CAS dependency (runs in any Python 3 environment).
"""
from fractions import Fraction


def add_poly(a, b):
    out = dict(a)
    for k, v in b.items():
        nv = out.get(k, Fraction(0)) + v
        if nv:
            out[k] = nv
        elif k in out:
            del out[k]
    return out


def mul_poly(a, b):
    out = {}
    for (p1, d1, k1), c1 in a.items():
        for (p2, d2, k2), c2 in b.items():
            mon = (p1 + p2, d1 + d2, k1 + k2)
            nv = out.get(mon, Fraction(0)) + c1 * c2
            if nv:
                out[mon] = nv
            elif mon in out:
                del out[mon]
    return out


def mul_quad(x, y, s_sq):
    """Multiply (a0 + a1*s) * (b0 + b1*s) modulo s^2 = s_sq."""
    a0, a1 = x
    b0, b1 = y
    c0 = add_poly(mul_poly(a0, b0), mul_poly(mul_poly(a1, b1), s_sq))
    c1 = add_poly(mul_poly(a0, b1), mul_poly(a1, b0))
    return c0, c1


def check_quartic_poly_algebra() -> None:
    """Exact polynomial identities over Q[p, D, s] / (s^2 - D^2 - 2 D p^2)."""
    ONE = {(0, 0, 0): Fraction(1)}
    D = {(0, 1, 0): Fraction(1)}
    P2 = {(2, 0, 0): Fraction(1)}
    P4 = {(4, 0, 0): Fraction(1)}
    D2 = {(0, 2, 0): Fraction(1)}
    S_SQ = add_poly(D2, mul_poly({(0, 1, 0): Fraction(2)}, P2))

    # h = p^2 + D - s; check (p^2 + D - s)(p^2 + D + s) == p^4
    p2_plus_d = add_poly(P2, D)
    prod = mul_quad((p2_plus_d, {(0, 0, 0): Fraction(-1)}), (p2_plus_d, ONE), S_SQ)
    assert prod[0] == P4 and not prod[1], f"quartic identity failed: {prod}"

    # Spin-projector weight identity: (s - D)*(s + D) == 2*D*p^2
    lhs_num = add_poly(S_SQ, mul_poly({(0, 0, 0): Fraction(-1)}, D2))
    rhs_num = mul_poly({(0, 1, 0): Fraction(2)}, P2)
    assert lhs_num == rhs_num, f"projector identity failed: {lhs_num} != {rhs_num}"

    # Denominator upper/lower bound polynomial identity: (D + p^2)^2 - s^2 == p^4 >= 0
    upper_sq_diff = add_poly(mul_poly(p2_plus_d, p2_plus_d), mul_poly({(0, 0, 0): Fraction(-1)}, S_SQ))
    assert upper_sq_diff == P4, f"denominator bound identity failed: {upper_sq_diff}"
    print("PASS: Exact algebraic quartic dispersion & spin-projector identities over Q")


def check_ring_poly_algebra() -> None:
    """Exact polynomial identities over Q[p, D, k, s] / (s^2 - D^2 - k^2 p^2)."""
    ONE = {(0, 0, 0): Fraction(1)}
    P2 = {(2, 0, 0): Fraction(1)}
    D2 = {(0, 2, 0): Fraction(1)}
    K2 = {(0, 0, 2): Fraction(1)}
    K4 = {(0, 0, 4): Fraction(1)}
    S_RING_SQ = add_poly(D2, mul_poly(K2, P2))

    # Ring square identity: k^2 (p^2 - s - E_edge) == (s - k^2/2)^2 where E_edge = -k^2/4 - D^2/k^2
    lhs_0 = add_poly(mul_poly(K2, P2), add_poly(mul_poly({(0, 0, 0): Fraction(1, 4)}, K4), D2))
    lhs_1 = {(0, 0, 2): Fraction(-1)}
    rhs = mul_quad(
        (mul_poly({(0, 0, 0): Fraction(-1, 2)}, K2), ONE),
        (mul_poly({(0, 0, 0): Fraction(-1, 2)}, K2), ONE),
        S_RING_SQ,
    )
    assert lhs_0 == rhs[0] and lhs_1 == rhs[1], f"ring square identity failed: {(lhs_0, lhs_1)} != {rhs}"

    # Rationalized factor: s^2 - k^4/4 == k^2 p^2 - (k^4/4 - D^2) == k^2 (p^2 - p0^2)
    diff_sq = add_poly(S_RING_SQ, mul_poly({(0, 0, 0): Fraction(-1, 4)}, K4))
    p0_sq_times_k2 = add_poly(mul_poly({(0, 0, 0): Fraction(1, 4)}, K4), mul_poly({(0, 0, 0): Fraction(-1)}, D2))
    target_rhs = add_poly(mul_poly(K2, P2), mul_poly({(0, 0, 0): Fraction(-1)}, p0_sq_times_k2))
    assert diff_sq == target_rhs
    print("PASS: Exact algebraic supercritical ring square identities over Q")


def check_sampled_rational_relations() -> None:
    """Sampled rational scalar checks (not universal Hilbert-space proofs)."""
    # Sampled rational scalar inequality checking p * x_sq * (C * p^2)^2 / (eps + h) <= C^2 * p * x_sq / b
    for C_val in [Fraction(1, 3), Fraction(3, 2)]:
        for p_val in [Fraction(1, 4), Fraction(2, 5)]:
            b_val = Fraction(1, 2)
            eps_val = Fraction(1, 100)
            h_val = b_val * (p_val ** 4) + Fraction(1, 1000) * (p_val ** 6)
            x_sq = Fraction(4, 9)
            r_sq = (C_val * (p_val ** 2)) ** 2
            lhs = p_val * x_sq * r_sq / (eps_val + h_val)
            rhs = (C_val ** 2) * p_val * x_sq / b_val
            assert lhs <= rhs

    # Sampled ring curvature cancellation: a0 = 4 p0^2 / k^2 => p0^2 / a0 = k^2 / 4
    for D_val in [Fraction(1, 2), Fraction(3, 5)]:
        for k_val in [Fraction(3, 2), Fraction(7, 4)]:
            p0_sq_val = (k_val ** 2) / 4 - (D_val ** 2) / (k_val ** 2)
            assert p0_sq_val > 0
            a0_val = 4 * p0_sq_val / (k_val ** 2)
            assert p0_sq_val / a0_val == (k_val ** 2) / 4

    # Sampled logarithmic splitting & log-derivative algebraic quotient (4c p^3)/(4c (eps + c p^4))
    for M0, M2, D_val in [(Fraction(7, 10), Fraction(27, 20), Fraction(1, 2)), (Fraction(1, 2), Fraction(1, 2), Fraction(1, 3))]:
        L_minus = M2 / 4
        L_plus = M2 / 4 + M0 / (2 * D_val)
        assert L_plus - L_minus == M0 / (2 * D_val) > 0
        c_val = Fraction(1) / (2 * D_val)
        for p_val in [Fraction(1, 5), Fraction(3, 4)]:
            eps_val = Fraction(1, 1000)
            num = 4 * c_val * (p_val ** 3)
            den = 4 * c_val * (eps_val + c_val * (p_val ** 4))
            assert num / den == (p_val ** 3) / (eps_val + c_val * (p_val ** 4))
    print("PASS: Sampled rational arithmetic checks (compression scalars, L_+ - L_- gap, log quotient, ring curvature)")


def main() -> None:
    check_quartic_poly_algebra()
    check_ring_poly_algebra()
    check_sampled_rational_relations()
    print("EXACT_ALL_PASS")


if __name__ == "__main__":
    main()
