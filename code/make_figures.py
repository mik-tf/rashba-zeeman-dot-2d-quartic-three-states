#!/usr/bin/env python3
"""Generate publication figures for the 2D radial Rashba-Zeeman quantum dot paper."""
import math
from pathlib import Path
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from verify_rashba_dot import bessel_j_array, radial_bs_eigenvalues

FIG_DIR = Path(__file__).resolve().parent.parent / "figures"
FIG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams.update(
    {
        "font.family": "serif",
        "font.size": 10,
        "axes.titlesize": 10.5,
        "axes.labelsize": 10,
        "legend.fontsize": 8.5,
        "xtick.labelsize": 9,
        "ytick.labelsize": 9,
        "axes.linewidth": 0.8,
        "lines.linewidth": 1.6,
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.08,
    }
)


def make_fig1() -> None:
    D = 0.5
    p = np.linspace(0.0, 1.8, 500)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0))

    # Panel (a): dispersion curves lambda_-(p) shifted by +D
    for alpha_R, label, ls, col in [
        (0.6, r"Subcritical ($\alpha_R = 0.6$, quadratic)", "--", "#4c72b0"),
        (1.0, r"Quartic critical ($\alpha_R = 1.0 = \sqrt{2D}$)", "-", "#c44e52"),
        (1.4, r"Supercritical ($\alpha_R = 1.4$, ring $p_0>0$)", "-.", "#55a868"),
    ]:
        s = np.sqrt(D ** 2 + (alpha_R ** 2) * (p ** 2))
        lam_m = p ** 2 - s
        ax1.plot(p, lam_m, linestyle=ls, color=col, label=label)
    ax1.axhline(-D, color="0.55", linestyle=":", linewidth=1.0)
    p0 = math.sqrt(0.25 * 1.4 ** 2 - D ** 2 / 1.4 ** 2)
    E_ring = -0.25 * 1.4 ** 2 - D ** 2 / 1.4 ** 2
    ax1.plot([0.0], [-D], "o", color="#c44e52", markersize=5)
    ax1.plot([p0], [E_ring], "s", color="#55a868", markersize=5)
    ax1.annotate(r"$(0, -D)$", xy=(0.0, -D), xytext=(0.14, -D + 0.15), fontsize=8.5,
                 arrowprops=dict(arrowstyle="->", lw=0.8, color="#c44e52"))
    ax1.annotate(r"$(p_0, E_{\mathrm{edge}})$", xy=(p0, E_ring), xytext=(p0 + 0.14, E_ring - 0.18), fontsize=8.5,
                 arrowprops=dict(arrowstyle="->", lw=0.8, color="#55a868"))
    ax1.set_xlabel(r"Radial momentum $p$")
    ax1.set_ylabel(r"Lower dispersion $\lambda_-(p)$")
    ax1.set_title(r"(a) Lower band across regimes ($D = 0.5$)")
    ax1.set_xlim(0.0, 1.8)
    ax1.set_ylim(-0.9, 1.4)
    ax1.legend(loc="upper left", frameon=False)
    ax1.grid(True, alpha=0.22)

    # Panel (b): radial ket norms ||Phi_{n-1}(p)|| for sech^2 r at criticality
    xi, wi = np.polynomial.legendre.leggauss(96)
    r = 6.0 * (xi + 1.0)
    dr = 6.0 * wi
    U_r = 1.0 / np.cosh(r) ** 2
    ps = np.geomspace(1e-3, 1.2, 160)
    alpha_R = 1.0
    s_p = np.sqrt(D ** 2 + (alpha_R ** 2) * (ps ** 2))
    v1 = alpha_R * ps / np.sqrt(2.0 * s_p * (s_p + D))
    v2 = np.sqrt((s_p + D) / (2.0 * s_p))

    specs = [
        (-1, r"$n=0$ ($j=-1/2$): $O(1)$", "-", "#c44e52"),
        (0, r"$n=+1$ ($j=+1/2$): $O(p)$, $\sqrt{L_+}$", "-", "#4c72b0"),
        (-2, r"$n=-1$ ($j=-3/2$): $O(p)$, $\sqrt{L_-}$", "--", "#dd8452"),
        (1, r"$n=+2$ ($j=+3/2$): $O(p^2)$", "-.", "#55a868"),
        (-3, r"$n=-2$ ($j=-5/2$): $O(p^2)$", ":", "#8172b3"),
    ]
    pr = np.outer(ps, r)
    for m, lbl, ls, col in specs:
        jm = bessel_j_array(m, pr)
        jm1 = bessel_j_array(m + 1, pr)
        norms = np.sqrt(np.sum(U_r[None, :] * ((v1[:, None] * jm) ** 2 + (v2[:, None] * jm1) ** 2) * (r * dr)[None, :], axis=1))
        ax2.loglog(ps, norms, linestyle=ls, color=col, label=lbl)

    ax2.set_xlabel(r"Radial momentum $p$")
    ax2.set_ylabel(r"Weighted ket norm $\|\Phi_{n-1}(p)\|$")
    ax2.set_title(r"(b) Small-$p$ ket scaling ($U = \mathrm{sech}^2 r$, $\alpha_R^2 = 2D$)")
    ax2.set_xlim(1e-3, 1.2)
    ax2.set_ylim(1e-6, 1.5)
    ax2.legend(loc="lower right", frameon=False)
    ax2.grid(True, which="both", alpha=0.2)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_dispersion_trichotomy.png", dpi=300)
    fig.savefig(FIG_DIR / "fig1_dispersion_trichotomy.pdf")
    plt.close(fig)


def make_fig2() -> None:
    D = 0.5
    alpha_R = 1.0
    c = 1.0 / (2.0 * D)
    M0 = math.log(2.0)
    M2 = 1.3523140160545435  # 9/8 zeta(3)
    L_minus = M2 / 4.0
    L_plus = M2 / 4.0 + M0 / (2.0 * D)
    lim_p = 4.0 * c / L_plus
    lim_m = 4.0 * c / L_minus

    eps_grid = np.geomspace(1e-11, 1e-3, 17)
    n0_ratio, np_prod, nm_prod = [], [], []
    n2p_vals, n2m_vals = [], []

    for eps in eps_grid:
        v0 = radial_bs_eigenvalues(-1, alpha_R, D, float(eps))[0]
        vp = radial_bs_eigenvalues(0, alpha_R, D, float(eps))[0]
        vm = radial_bs_eigenvalues(-2, alpha_R, D, float(eps))[0]
        v2p = radial_bs_eigenvalues(1, alpha_R, D, float(eps))[0]
        v2m = radial_bs_eigenvalues(-3, alpha_R, D, float(eps))[0]
        pred0 = 4.0 * math.sqrt(c * float(eps)) / (math.pi * M0)
        n0_ratio.append(v0 / pred0)
        ln_e = math.log(1.0 / float(eps))
        np_prod.append(vp * ln_e)
        nm_prod.append(vm * ln_e)
        n2p_vals.append(v2p)
        n2m_vals.append(v2m)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0))

    # Panel (a): n=0 ratio -> 1 and |n|>=2 finite positive thresholds
    ax1.semilogx(eps_grid, n0_ratio, "o-", color="#c44e52", markersize=4,
                 label=r"$n=0$: $v_1(\varepsilon)\,\pi M_0 / (4\sqrt{c\varepsilon}) \to 1$")
    ax1.axhline(1.0, color="#c44e52", linestyle=":", linewidth=1.0)
    ax1.semilogx(eps_grid, n2p_vals, "s--", color="#55a868", markersize=3.8,
                 label=r"$n=+2$ ($j=+3/2$): $v_1(\varepsilon) \to v_c > 0$")
    ax1.semilogx(eps_grid, n2m_vals, "^-.", color="#8172b3", markersize=3.8,
                 label=r"$n=-2$ ($j=-5/2$): $v_1(\varepsilon) \to v_c > 0$")
    ax1.invert_xaxis()
    ax1.set_xlabel(r"Binding energy $\varepsilon = -D - E$")
    ax1.set_ylabel(r"Normalized threshold / coupling $v_1(\varepsilon)$")
    ax1.set_title(r"(a) Algebraic $n=0$ channel vs. gapped $|n| \geq 2$")
    ax1.set_ylim(0.0, 10.5)
    ax1.legend(loc="center left", frameon=False)
    ax1.grid(True, which="both", alpha=0.22)

    # Panel (b): spin-channel logarithmic split n=+1 vs n=-1
    ax2.semilogx(eps_grid, np_prod, "o-", color="#4c72b0", markersize=4,
                 label=r"$n=+1$ ($j=+1/2$): $v_1(\varepsilon)\ln(1/\varepsilon)$")
    ax2.axhline(lim_p, color="#4c72b0", linestyle=":", linewidth=1.2,
                label=rf"Limit $4c/L_+ = {lim_p:.4f}$")
    ax2.semilogx(eps_grid, nm_prod, "D-", color="#dd8452", markersize=4,
                 label=r"$n=-1$ ($j=-3/2$): $v_1(\varepsilon)\ln(1/\varepsilon)$")
    ax2.axhline(lim_m, color="#dd8452", linestyle="--", linewidth=1.2,
                label=rf"Limit $4c/L_- = {lim_m:.4f}$")
    ax2.invert_xaxis()
    ax2.set_xlabel(r"Binding energy $\varepsilon = -D - E$")
    ax2.set_ylabel(r"Logarithmic rate product $v_1(\varepsilon)\ln(1/\varepsilon)$")
    ax2.set_title(r"(b) Spin-channel logarithmic splitting ($L_+ > L_-$)")
    ax2.set_ylim(2.5, 13.5)
    ax2.legend(loc="center left", frameon=False)
    ax2.grid(True, which="both", alpha=0.22)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_critical_thresholds.png", dpi=300)
    fig.savefig(FIG_DIR / "fig2_critical_thresholds.pdf")
    plt.close(fig)


def make_fig3() -> None:
    D = 0.5
    alpha_ring = 1.5
    p0 = math.sqrt(0.25 * alpha_ring ** 2 - (D ** 2) / (alpha_ring ** 2))
    s0 = math.sqrt(D ** 2 + (alpha_ring ** 2) * (p0 ** 2))
    v_minus_1 = alpha_ring * p0 / math.sqrt(2.0 * s0 * (s0 + D))
    v_minus_2 = math.sqrt((s0 + D) / (2.0 * s0))

    xi, wi = np.polynomial.legendre.leggauss(120)
    r = 6.0 * (xi + 1.0)
    dr = 6.0 * wi
    U_r = 1.0 / np.cosh(r) ** 2

    eps_grid = np.geomspace(1e-9, 1e-4, 11)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.0))

    channels = [
        (-1, r"$j=-1/2$ ($n=0$)", "-", "o", "#c44e52"),
        (0, r"$j=+1/2$ ($n=+1$)", "--", "s", "#4c72b0"),
        (-2, r"$j=-3/2$ ($n=-1$)", "-.", "^", "#dd8452"),
        (1, r"$j=+3/2$ ($n=+2$)", ":", "D", "#55a868"),
        (-3, r"$j=-5/2$ ($n=-2$)", "--", "v", "#8172b3"),
    ]
    for m, lbl, ls, mk, col in channels:
        jm = bessel_j_array(m, p0 * r)
        jm1 = bessel_j_array(m + 1, p0 * r)
        phi_sq = float(np.sum(U_r * ((v_minus_1 * jm) ** 2 + (v_minus_2 * jm1) ** 2) * r * dr))
        c_j = (math.pi ** 2) * (alpha_ring ** 2) * (phi_sq ** 2) / 4.0
        ratios = []
        for eps in eps_grid:
            v1 = radial_bs_eigenvalues(m, alpha_ring, D, float(eps), p0=p0)[0]
            ratios.append(v1 / math.sqrt(float(eps) / c_j))
        ax1.semilogx(eps_grid, ratios, linestyle=ls, marker=mk, markersize=4, color=col, label=lbl)

    ax1.axhline(1.0, color="0.4", linestyle=":", linewidth=1.0)
    ax1.invert_xaxis()
    ax1.set_xlabel(r"Binding energy $\varepsilon = E_{\mathrm{edge}} - E$")
    ax1.set_ylabel(r"Ratio $v_1(\varepsilon) / \sqrt{\varepsilon / c_j}$")
    ax1.set_title(r"(a) Supercritical ring collapse ($\alpha_R = 1.5 > \sqrt{2D}$)")
    ax1.set_ylim(0.82, 1.15)
    ax1.legend(loc="lower right", frameon=True, framealpha=0.94, ncol=1, fontsize=7.6)
    ax1.grid(True, which="both", alpha=0.22)

    # Panel (b): Sampled critical couplings at eps = 1e-8 across |n| <= 5 (illustrative only)
    ns = list(range(-5, 6))
    v_th = []
    for n in ns:
        m = n - 1
        v_th.append(radial_bs_eigenvalues(m, 1.0, D, 1e-8)[0])
    v_grid = np.linspace(0.02, 10.0, 250)
    counts = [sum(1 for vt in v_th if v > vt) for v in v_grid]
    v2_n0 = radial_bs_eigenvalues(-1, 1.0, D, 1e-8)[1]
    ax2.step(v_grid, counts, where="post", color="#4c72b0", linewidth=2.0,
             label=r"Sampled ground states at $\varepsilon = 10^{-8}$ ($|n| \leq 5$)")
    ax2.axvline(v2_n0, color="#c44e52", linestyle="--", linewidth=1.2,
                label=rf"Sampled estimate $v_2(0, 10^{{-8}}) \approx {v2_n0:.2f}$")
    ax2.set_xlabel(r"Potential depth $v$")
    ax2.set_ylabel(r"Sampled channel count at $\varepsilon = 10^{-8}$")
    ax2.set_title(r"(b) Critical three-channel plateau ($\alpha_R^2 = 2D$, $D = 0.5$)")
    ax2.set_xlim(0.0, 10.0)
    ax2.set_ylim(0.0, 8.5)
    ax2.legend(loc="upper right", fontsize=7.6, frameon=True, framealpha=0.94)
    ax2.grid(True, alpha=0.22)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig3_ring_comparison.png", dpi=300)
    fig.savefig(FIG_DIR / "fig3_ring_comparison.pdf")
    plt.close(fig)


def main() -> None:
    make_fig1()
    make_fig2()
    make_fig3()
    print("Generated 3 figures (PNG + PDF) in", FIG_DIR)


if __name__ == "__main__":
    main()
