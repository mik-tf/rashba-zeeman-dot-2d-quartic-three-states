#!/usr/bin/env python3
"""Independent pure-NumPy/mpmath verification for the 2D radial Rashba-Zeeman
quantum dot at quartic criticality and in the supercritical ring regime.

Zero SciPy dependency (runs in the standard 'math' venv).
"""
import math
import numpy as np
import mpmath as mp

mp.mp.dps = 50


def bessel_j_array(m: int, x: np.ndarray) -> np.ndarray:
    """Compute J_m(x) for integer m and 1D/2D array x >= 0 via Miller's backward
    recurrence (plus small-x power series), accurate to machine precision."""
    sign = 1.0
    n = m
    if n < 0:
        n = -n
        if n % 2 == 1:
            sign = -1.0

    x_arr = np.asarray(x, dtype=np.float64)
    shape = x_arr.shape
    xf = x_arr.ravel()
    out = np.empty_like(xf)

    small = xf < 2.0
    if np.any(small):
        xs = xf[small]
        half_x = 0.5 * xs
        term = (half_x ** n) / math.factorial(n)
        acc = term.copy()
        neg_hx2 = -(half_x * half_x)
        for k in range(1, 22):
            term = term * (neg_hx2 / (k * (n + k)))
            acc = acc + term
            if np.max(np.abs(term)) < 1e-18:
                break
        out[small] = sign * acc

    rest = ~small
    if np.any(rest):
        xr_all = xf[rest]
        out_rest = np.empty_like(xr_all)
        bins = [(2.0, 12.0), (12.0, 40.0), (40.0, 120.0), (120.0, float("inf"))]
        for lo, hi in bins:
            bm = (xr_all >= lo) & (xr_all < hi)
            if not np.any(bm):
                continue
            xr = xr_all[bm]
            x_max = float(np.max(xr))
            K = max(n + 40, int(1.5 * x_max) + 45)
            if K % 2 == 1:
                K += 1
            j_curr = np.full_like(xr, 1e-200)
            j_next = np.zeros_like(xr)
            norm = np.zeros_like(xr)
            j_target = np.zeros_like(xr)
            if n == K:
                j_target = j_curr.copy()

            inv_x = 1.0 / xr
            for k in range(K, 0, -1):
                j_prev = (2.0 * k) * inv_x * j_curr - j_next
                big = np.abs(j_prev) > 1e100
                if np.any(big):
                    j_prev[big] *= 1e-100
                    j_curr[big] *= 1e-100
                    norm[big] *= 1e-100
                    j_target[big] *= 1e-100
                if (k - 1) == 0:
                    norm += j_prev
                elif (k - 1) % 2 == 0:
                    norm += 2.0 * j_prev
                if (k - 1) == n:
                    j_target = j_prev.copy()
                j_next = j_curr
                j_curr = j_prev

            out_rest[bm] = sign * (j_target / norm)
        out[rest] = out_rest

    return out.reshape(shape)


def verify_bessel_vs_mpmath() -> None:
    print("=== [1] Pure-NumPy Bessel J_m Cross-Check vs mpmath (dps=50) ===")
    test_x = np.array([1e-10, 1e-4, 0.25, 1.5, 7.0, 25.0, 60.0])
    max_err = 0.0
    for m in [-4, -3, -2, -1, 0, 1, 2, 3]:
        vals = bessel_j_array(m, test_x)
        for xi, vi in zip(test_x, vals):
            ref = float(mp.besselj(m, mp.mpf(float(xi))))
            err = abs(vi - ref)
            max_err = max(max_err, err)
            assert err < 1e-13, f"Bessel mismatch m={m}, x={xi}: {vi} vs {ref}"
    print(f"PASS: Bessel J_m across m in [-4..3], x in [1e-10..60]: max_abs_err = {max_err:.3e}")


def verify_symbolic_and_mpmath_identities() -> None:
    print("\n=== [2] 50-Digit mpmath Dispersion, Projector & Moment Checks ===")
    # Moments of U(r) = sech^2(r) on (0, inf) with r dr measure
    M0 = mp.quad(lambda r: r / mp.cosh(r) ** 2, [0, mp.inf])
    M2 = mp.quad(lambda r: (r ** 3) / mp.cosh(r) ** 2, [0, mp.inf])
    M4 = mp.quad(lambda r: (r ** 5) / mp.cosh(r) ** 2, [0, mp.inf])
    M0_exact = mp.log(2)
    M2_exact = mp.mpf(9) / 8 * mp.zeta(3)
    M4_exact = mp.mpf(225) / 32 * mp.zeta(5)
    assert abs(M0 - M0_exact) < mp.mpf("1e-45")
    assert abs(M2 - M2_exact) < mp.mpf("1e-45")
    assert abs(M4 - M4_exact) < mp.mpf("1e-44")
    print(f"M0 = {mp.nstr(M0, 20)} (exact ln 2, diff={mp.nstr(abs(M0 - M0_exact), 3)})")
    print(f"M2 = {mp.nstr(M2, 20)} (exact 9/8 zeta(3), diff={mp.nstr(abs(M2 - M2_exact), 3)})")
    print(f"M4 = {mp.nstr(M4, 20)} (exact 225/32 zeta(5), diff={mp.nstr(abs(M4 - M4_exact), 3)})")

    # Check quartic criticality identities for several D > 0 and p >= 0
    for D_val in [mp.mpf("0.25"), mp.mpf("0.5"), mp.mpf("1.75")]:
        for p_val in [mp.mpf("0.01"), mp.mpf("0.5"), mp.mpf("2.0"), mp.mpf("10.0")]:
            s = mp.sqrt(D_val ** 2 + 2 * D_val * p_val ** 2)
            h1 = p_val ** 2 + D_val - s
            h2 = p_val ** 4 / (p_val ** 2 + D_val + s)
            assert abs(h1 - h2) < mp.mpf("1e-45")
            lb = p_val ** 4 / (2 * D_val + 2 * p_val ** 2)
            ub = p_val ** 4 / (2 * D_val)
            assert lb <= h2 <= ub
            # Upper spin projector weight (1 - D/s)/2 = D p^2 / (s(s+D))
            w1 = (1 - D_val / s) / 2
            w2 = D_val * p_val ** 2 / (s * (s + D_val))
            assert abs(w1 - w2) < mp.mpf("1e-45")

    # Check supercritical ring identity lambda_-(p) - E_edge = (s - alpha_R^2/2)^2 / alpha_R^2
    for D_val, a_val in [(mp.mpf("0.5"), mp.mpf("1.5")), (mp.mpf("1.0"), mp.mpf("2.2"))]:
        p0_sq = a_val ** 2 / 4 - D_val ** 2 / a_val ** 2
        E_edge = -a_val ** 2 / 4 - D_val ** 2 / a_val ** 2
        for p_val in [mp.mpf("0.1"), mp.sqrt(p0_sq), mp.mpf("3.0")]:
            s = mp.sqrt(D_val ** 2 + a_val ** 2 * p_val ** 2)
            lam_minus = p_val ** 2 - s
            diff_ring = lam_minus - E_edge
            exact_sq = (s - a_val ** 2 / 2) ** 2 / (a_val ** 2)
            assert abs(diff_ring - exact_sq) < mp.mpf("1e-45")
    print("PASS: 50-digit algebraic identities verified for quartic criticality and ring regime.")


def radial_bs_eigenvalues(
    m: int,
    alpha_R: float,
    D: float,
    eps: float,
    potential: str = "sech2",
    N_r: int = 84,
    N_k: int = 240,
    p0: float = 0.0,
) -> np.ndarray:
    """Compute top eigenvalues of the radial Birman-Schwinger operator K_m(E)
    with E = E_edge - eps, returning v_k = 1 / mu_k(K_m) sorted ascending."""
    xi, wi = np.polynomial.legendre.leggauss(N_r)
    if potential == "sech2":
        R_max = 12.0
        r = 0.5 * R_max * (xi + 1.0)
        dr = 0.5 * R_max * wi
        w_r = 1.0 / np.cosh(r)
    elif potential == "gauss":
        R_max = 6.0
        r = 0.5 * R_max * (xi + 1.0)
        dr = 0.5 * R_max * wi
        w_r = np.exp(-0.5 * r * r)
    else:
        raise ValueError(potential)

    if alpha_R ** 2 <= 2.0 * D:
        E_edge = -D
        knots = [0.0, 1e-4, 1e-3, 5e-3, 0.02, 0.08, 0.25, 0.7, 2.0, 8.0, 18.0]
    else:
        E_edge = -0.25 * alpha_R ** 2 - (D ** 2) / (alpha_R ** 2)
        # Cluster knots around p0 as well as 0 and tail
        knots = sorted(
            {
                0.0,
                max(0.0, p0 - 0.35),
                max(0.0, p0 - 0.08),
                max(0.0, p0 - 0.015),
                max(0.0, p0 - 0.002),
                max(0.0, p0 - 2e-4),
                max(0.0, p0 - 2e-5),
                p0,
                p0 + 2e-5,
                p0 + 2e-4,
                p0 + 0.002,
                p0 + 0.015,
                p0 + 0.08,
                p0 + 0.35,
                2.5,
                8.0,
                18.0,
            }
        )
    E = E_edge - eps

    ks, dks = [], []
    per = max(16, N_k // (len(knots) - 1))
    xk, wk = np.polynomial.legendre.leggauss(per)
    for a, b in zip(knots[:-1], knots[1:]):
        if b > a:
            ks.append(0.5 * (b - a) * xk + 0.5 * (a + b))
            dks.append(0.5 * (b - a) * wk)
    k = np.concatenate(ks)
    dk = np.concatenate(dks)

    kr = np.outer(k, r)
    weight_r = w_r * np.sqrt(r * dr)
    weight_k = np.sqrt(k * dk)
    Um = bessel_j_array(m, kr) * weight_r[None, :] * weight_k[:, None]
    Um1 = bessel_j_array(m + 1, kr) * weight_r[None, :] * weight_k[:, None]

    det = (k ** 2 - E) ** 2 - (D ** 2 + (alpha_R ** 2) * (k ** 2))
    d11 = (k ** 2 - D - E) / det
    d12 = (alpha_R * k) / det
    d22 = (k ** 2 + D - E) / det

    K11 = (Um.T * d11) @ Um
    K12 = (Um.T * d12) @ Um1
    K22 = (Um1.T * d22) @ Um1
    K = np.block([[K11, K12], [K12.T, K22]])
    ev = np.linalg.eigvalsh(K)[::-1]
    pos = ev[ev > 1e-12]
    return 1.0 / pos[:4]


def verify_critical_trichotomy() -> None:
    print("\n=== [3] Quartic Criticality Trichotomy (U = sech^2 r, D = 0.5, alpha_R = 1.0) ===")
    D = 0.5
    alpha_R = 1.0
    c = 1.0 / (2.0 * D)
    M0 = math.log(2.0)
    M2 = float(mp.mpf(9) / 8 * mp.zeta(3))
    L_minus = M2 / 4.0
    L_plus = M2 / 4.0 + (alpha_R ** 2) * M0 / (4.0 * D ** 2)
    print(f"M0 = {M0:.10f}, M2 = {M2:.10f}")
    print(f"L_- = {L_minus:.10f} (4c/L_- = {4*c/L_minus:.6f})")
    print(f"L_+ = {L_plus:.10f} (4c/L_+ = {4*c/L_plus:.6f})")
    assert L_plus > L_minus

    print("\nChannel n = 0 (m = -1, j = -1/2): algebraic collapse eps/v^2 -> pi^2 M0^2 / (16c)")
    ratios_n0 = []
    for eps in [1e-4, 1e-5, 1e-6, 1e-7, 1e-8, 1e-9, 1e-10, 1e-11]:
        vs = radial_bs_eigenvalues(-1, alpha_R, D, eps)
        pred = 4.0 * math.sqrt(c * eps) / (math.pi * M0)
        ratio = vs[0] / pred
        ratios_n0.append(ratio)
        print(f"  eps={eps:.0e}: v1={vs[0]:.10f}, pred={pred:.10f}, v1/pred={ratio:.6f}, v2={vs[1]:.6f}")
    assert abs(ratios_n0[-1] - 1.0) < 5e-5
    assert vs[1] > 2.5

    print("\nLogarithmic doublet n = +1 (m = 0, j = +1/2) vs n = -1 (m = -2, j = -3/2):")
    lim_p = 4.0 * c / L_plus
    lim_m = 4.0 * c / L_minus
    for eps in [1e-5, 1e-7, 1e-9, 1e-11]:
        vp = radial_bs_eigenvalues(0, alpha_R, D, eps)
        vm = radial_bs_eigenvalues(-2, alpha_R, D, eps)
        ln_e = math.log(1.0 / eps)
        print(
            f"  eps={eps:.0e}: n=+1 v1*ln={vp[0]*ln_e:.6f} (lim={lim_p:.6f}, v2={vp[1]:.4f}) | "
            f"n=-1 v1*ln={vm[0]*ln_e:.6f} (lim={lim_m:.6f}, v2={vm[1]:.4f})"
        )
    assert abs(vp[0] * math.log(1e11) - lim_p) < 0.2
    assert abs(vm[0] * math.log(1e11) - lim_m) < 0.2
    assert vp[0] < vm[0]
    assert vp[1] > 4.5 and vm[1] > 6.5

    print("\nHigher angular channels |n| >= 2 at eps = 1e-8 (positive thresholds v_c > 0):")
    for m in [-5, -4, -3, 1, 2, 3]:
        vs = radial_bs_eigenvalues(m, alpha_R, D, 1e-8)
        n = m + 1
        j = m + 0.5
        print(f"  m={m:2d} (n={n:+2d}, j={j:+4.1f}): v1(1e-8) = {vs[0]:.6f}")
        assert vs[0] > 3.5

    # Also test Gaussian potential U(r) = exp(-r^2) for universality
    print("\nUniversality check for U(r) = exp(-r^2) (M0 = 0.5, M2 = 0.5, D = 0.5, alpha_R = 1.0):")
    M0_g = 0.5
    M2_g = 0.5
    Lm_g = M2_g / 4.0
    Lp_g = M2_g / 4.0 + M0_g / (2.0 * D)
    v0_g = radial_bs_eigenvalues(-1, alpha_R, D, 1e-9, potential="gauss")
    vp_g = radial_bs_eigenvalues(0, alpha_R, D, 1e-10, potential="gauss")
    vm_g = radial_bs_eigenvalues(-2, alpha_R, D, 1e-10, potential="gauss")
    v2_g = radial_bs_eigenvalues(1, alpha_R, D, 1e-8, potential="gauss")
    pred_g0 = 4.0 * math.sqrt(c * 1e-9) / (math.pi * M0_g)
    print(f"  n=0: v1/pred = {v0_g[0]/pred_g0:.6f} (target 1.0), v2 = {v0_g[1]:.6f} > 2.0")
    print(f"  n=+1: v1*ln = {vp_g[0]*math.log(1e10):.5f} (lim={4*c/Lp_g:.5f}), v2 = {vp_g[1]:.6f} > 2.0")
    print(f"  n=-1: v1*ln = {vm_g[0]*math.log(1e10):.5f} (lim={4*c/Lm_g:.5f}), v2 = {vm_g[1]:.6f} > 2.0")
    print(f"  n=+2: v1(1e-8) = {v2_g[0]:.6f} > 0")
    assert abs(v0_g[0] / pred_g0 - 1.0) < 1e-4
    assert v0_g[1] > 2.0 and vp_g[1] > 2.0 and vm_g[1] > 2.0
    assert v2_g[0] > 2.0


def verify_supercritical_ring() -> None:
    print("\n=== [4] Supercritical Ring Comparison (D = 0.5, |alpha_R| = 1.5 > 1) ===")
    D = 0.5
    alpha_R = 1.5
    p0 = math.sqrt(0.25 * alpha_R ** 2 - (D ** 2) / (alpha_R ** 2))
    s0 = math.sqrt(D ** 2 + (alpha_R ** 2) * (p0 ** 2))
    v_minus_1 = alpha_R * p0 / math.sqrt(2.0 * s0 * (s0 + D))
    v_minus_2 = math.sqrt((s0 + D) / (2.0 * s0))
    print(f"p0 = {p0:.10f}, E_edge = {-0.25*alpha_R**2 - D**2/alpha_R**2:.10f}")

    xi, wi = np.polynomial.legendre.leggauss(120)
    r = 6.0 * (xi + 1.0)
    dr = 6.0 * wi
    U_r = 1.0 / np.cosh(r) ** 2

    for m in [-3, -2, -1, 0, 1, 2]:
        jm = bessel_j_array(m, p0 * r)
        jm1 = bessel_j_array(m + 1, p0 * r)
        phi_sq = float(np.sum(U_r * ((v_minus_1 * jm) ** 2 + (v_minus_2 * jm1) ** 2) * r * dr))
        c_j = (math.pi ** 2) * (alpha_R ** 2) * (phi_sq ** 2) / 4.0
        # Test small eps convergence: v1 / (2 sqrt(eps) / (pi |alpha_R| phi_sq)) -> 1
        ratios = []
        for eps in [1e-5, 1e-7, 1e-9]:
            vs = radial_bs_eigenvalues(m, alpha_R, D, eps, p0=p0)
            pred_v = math.sqrt(eps / c_j)
            ratios.append(vs[0] / pred_v)
        print(
            f"  m={m:2d} (j={m+0.5:+4.1f}): ||Phi(p0)||^2={phi_sq:.8f}, c_j={c_j:.8f}, "
            f"v1/sqrt(eps/c_j) = {ratios[0]:.5f} -> {ratios[1]:.5f} -> {ratios[2]:.5f}"
        )
        assert abs(ratios[-1] - 1.0) < 1e-3

    # Sign-independence check for negative Rashba parameter alpha_R = -1.5
    v_pos = radial_bs_eigenvalues(0, 1.5, D, 1e-9, p0=p0)[0]
    v_neg = radial_bs_eigenvalues(0, -1.5, D, 1e-9, p0=p0)[0]
    print(f"Sign invariance check (m=0, eps=1e-9): alpha_R=+1.5 -> {v_pos:.10e}, alpha_R=-1.5 -> {v_neg:.10e}")
    assert abs(v_pos - v_neg) < 1e-15


def main() -> None:
    verify_bessel_vs_mpmath()
    verify_symbolic_and_mpmath_identities()
    verify_critical_trichotomy()
    verify_supercritical_ring()
    print("\nALL PASS")


if __name__ == "__main__":
    main()
