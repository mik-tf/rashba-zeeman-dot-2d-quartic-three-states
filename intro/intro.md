---
title: "Three trapped states at a flat band bottom: an introduction to the two-dimensional Rashba-Zeeman dot"
description: "A plain-language introduction to how tuning spin-orbit coupling against a perpendicular magnetic field flattens the energy floor of a two-dimensional quantum dot and produces three weakly bound states."
author: "Michaël Perreault"
date: "2026-12-31"
format: "article"
mainfont: "Latin Modern Roman"
mainfontoptions: "SmallCapsFont=Latin Modern Roman Caps"
sansfont: "Latin Modern Sans"
monofont: "Latin Modern Mono"
greekfont: "cmunrm.otf"
greekfontoptions: "BoldFont=cmunbx.otf,ItalicFont=cmunti.otf,BoldItalicFont=cmunbi.otf"
toc: false
header_footer_policy: "all"
footer: "© 2026 Michaël Perreault · CC BY 4.0"
pageof: true
date_footer: "YYYY-MM-DD"
header-includes:
  - |
    ```{=latex}
    \usepackage{float}\floatplacement{figure}{H}
    \usepackage{needspace}
    ```
header_title: "Three trapped states at a flat band bottom"
---

**Abstract.** Drop a single electron onto a flat semiconductor sheet and pull it gently toward a tiny circular dip. Ordinarily, a shallow dip in two dimensions always traps at least one bound state, no matter how faint the pull, because slow-moving waves linger around the bottom of a quadratic energy bowl. Switch on Rashba spin-orbit coupling and a perpendicular Zeeman magnetic field, and the bowl can flatten into a quartic trough or invert into a Mexican-hat ring. At the exact quartic balance between spin-orbit strength and magnetic splitting, a shallow circular dip traps not one bound state, and not an infinite ladder, but **exactly three** spin-coupled states with three distinct binding laws. It accompanies the research paper that contains the complete mathematical proofs.

**Keywords.** Rashba spin-orbit coupling; Zeeman field; quantum dot; quartic dispersion; weak-coupling bound states.

*Version 1.0.1, 2026-12-31. DOI: [10.5281/zenodo.25822290](https://doi.org/10.5281/zenodo.25822290). This text is licensed under CC BY 4.0.*

# From a bowl to a ring {#sec.bowl}

An ordinary quantum particle moving freely in a plane has kinetic energy $p^2$, where $p$ is the magnitude of its momentum. Near $p = 0$, the graph of energy against momentum looks like a simple parabola. In two dimensions, a parabolic energy minimum sits right on the edge of binding: any arbitrarily weak attractive short-range well $-v U(r)$ ($U \ge 0$, nonzero) traps a bound state, though its binding energy is tiny, decaying exponentially as $\exp(-C/v + O(1))$ when the depth $v$ tends to zero [Sim76].

In a two-dimensional electron gas with structural inversion asymmetry, Rashba spin-orbit coupling ties the electron's spin to its momentum, while a perpendicular magnetic field opens a Zeeman gap $2D$ between spin-up and spin-down states. The free Hamiltonian splits into two energy bands,
$$\lambda_{\pm}(p) = p^2 \pm \sqrt{D^2 + \alpha_R^2 p^2},$$
where $\alpha_R$ measures the Rashba coupling strength and $D > 0$ is the Zeeman half-splitting. As $\alpha_R$ increases relative to $D$, the lower band $\lambda_-(p)$ passes through three distinct geometries:

1. **Subcritical regime ($\alpha_R^2 < 2D$).** The Zeeman field keeps the minimum at $p = 0$, where $\lambda_-(p) = -D + (1 - \alpha_R^2/(2D)) p^2 + O(p^4)$ still rises quadratically.
2. **Quartic criticality ($\alpha_R^2 = 2D$).** The quadratic term cancels exactly. Near $p = 0$, the energy floor flattens to $\lambda_-(p) = -D + \frac{p^4}{2D} + O(p^6)$, so waves at small momentum carry almost no kinetic energy penalty.
3. **Supercritical ring regime ($\alpha_R^2 > 2D$).** The center $p = 0$ turns into a local maximum, and the true minimum lifts onto a circular ring of nonzero radius $p_0 = \sqrt{\alpha_R^2/4 - D^2/\alpha_R^2}$.

The transition across these three shapes, together with the resulting small-momentum wave amplitudes in each angular channel, is shown in Figure 1.

![Lower dispersion curve across regimes (left) and small-momentum weighted wave amplitudes across angular channels at quartic criticality (right). At criticality, the minimum at $(0, -D)$ becomes quartic while the supercritical curve drops to a ring minimum at $p_0 > 0$.](../figures/fig1_dispersion_trichotomy.png){width=84%}

Notice in particular how flat the red critical curve stays near zero momentum while the green supercritical curve dips below $-D$ onto the ring radius $p_0 > 0$.

<!-- audio-description
Figure 1 has two side-by-side panels. Left panel (a) plots the lower dispersion lambda_-(p) against radial momentum p from 0 to 1.8 for D = 0.5: subcritical alpha_R = 0.6 (blue dashed) rises quadratically from -0.5; quartic critical alpha_R = 1.0 (solid red) stays flat near (0, -0.5) before rising; supercritical alpha_R = 1.4 (green dash-dot) dips below -0.5 to a minimum at (p_0, E_edge). Right panel (b) is a log-log plot of weighted radial ket norms against p from 10^-3 to 1.2 for sech^2(r): n = 0 stays flat O(1), n = +1 and n = -1 rise linearly O(p) with n = +1 strictly above n = -1, and n = +2, -2 rise quadratically O(p^2).
-->

In the supercritical ring regime without a magnetic field ($D = 0$), Chaplik and Magarill [CM06] showed that a shallow radial well binds an infinite ladder of states, one in every angular momentum channel, with algebraic binding energies proportional to $v^2$. What happens right at the critical balance $\alpha_R^2 = 2D$, where the ring collapses to a single quartic point?

# Three channels and a hidden spin split {#sec.three}

Because the potential $U(r)$ depends only on distance from the origin, total angular momentum $j = m + 1/2$ is conserved. Labeling channels by the integer $n = j + 1/2 = m + 1$, each channel pairs an upper spin component with Bessel function $J_{n-1}(pr)$ and a lower spin component with $J_n(pr)$.

At low momentum $p$, the lower-band spinor is almost pure spin-down, with weight near $1$, while its spin-up partner carries a small linear factor proportional to $\alpha_R p / (2D)$. That single linear spin-orbit factor divides all integer channels into three sharply different classes:

- **The central channel ($n = 0$, $j = -1/2$).** Here $J_0(pr) \approx 1$, so the wave overlaps the potential at order $O(1)$. Against a quartic energy denominator $p^4/(2D) + \varepsilon$, a constant overlap creates a strong square-root singularity, trapping a bound state algebraically with $\varepsilon \sim \frac{\pi^2 M_0^2}{16c} v^2$, where $c = 1/(2D)$ and $M_0 = \int_0^\infty r U(r)\,dr$.
- **The logarithmic doublet ($n = \pm 1$, $j = +1/2$ and $j = -3/2$).** In both channels, the wave vanishes linearly as $O(p)$ at small momentum, producing a logarithmic singularity $\ln(1/\varepsilon)$ and exponential binding $\varepsilon_n = \exp(-4c/(L_n v) + O(1))$, i.e., $v \ln(1/\varepsilon_n) \to 4c/L_n$. Yet the two partners are not equal. For $n = -1$ ($j = -3/2$), the spin-up component carries $J_{-2}(pr) = O(p^2)$ and drops out at leading order, leaving only the spin-down weight $L_- = M_2/4$ (with $M_2 = \int_0^\infty r^3 U(r)\,dr$). For $n = +1$ ($j = +1/2$), the spin-up component carries $J_0(pr) \approx 1$, and its linear spin-orbit amplitude contributes an extra positive term $M_0/(2D)$, giving $L_+ = M_2/4 + M_0/(2D) > L_-$. As a result, the $j = +1/2$ state binds exponentially more strongly than $j = -3/2$ for every nonzero nonnegative short-range well.
- **All higher channels ($|n| \ge 2$).** Both spin components vanish at least as $O(p^2)$ uniformly across all $|n| \ge 2$, which tames the $p^4$ energy denominator completely. Every channel with $|n| \ge 2$ remains unbound until the depth $v$ exceeds a strictly positive threshold $v_c(j) > 0$.

Figure 2 illustrates this separation numerically for the smooth well $U(r) = \mathrm{sech}^2 r$ at $D = 0.5$, $\alpha_R = 1.0$.

![Weak-coupling thresholds at quartic criticality for $U(r) = \mathrm{sech}^2 r$, $D = 0.5$, $\alpha_R = 1.0$. Left: the $n=0$ channel follows its predicted square-root scaling while the plotted $n = \pm 2$ channels remain bounded away from zero. Right: the $n = +1$ and $n = -1$ channels approach their separated logarithmic asymptotes $4c/L_+$ and $4c/L_-$.](../figures/fig2_critical_thresholds.png){width=84%}

The two logarithmic branches remain cleanly separated across eight orders of magnitude in binding energy, while both $|n| = 2$ curves stay bounded well away from zero coupling.

<!-- audio-description
Figure 2 has two side-by-side panels over binding energy epsilon from 10^-3 down to 10^-11 on a reversed log axis. Left panel (a) shows the normalized threshold ratio for n = 0 converging to 1.0 (red line) while n = +2 (green squares near 4.0) and n = -2 (purple triangles near 9.1) stay flat at positive critical couplings. Right panel (b) plots v_1(epsilon) ln(1/epsilon) for n = +1 (blue circles) approaching the dotted limit 3.8789 and n = -1 (orange diamonds) approaching the dashed limit 11.8316.
-->

# Why no fourth weak state can appear {#sec.fourth}

Knowing that one state appears in each of $n = -1, 0, +1$ and none in $|n| \ge 2$ still leaves one subtle question: could the same channel $n = 0$ or $n = \pm 1$ trap a second bound state as soon as $v > 0$?

The research paper rules this out by compressing the integral operator in each of the three critical channels onto the orthogonal complement of its single leading small-momentum vector. Any state orthogonal to that one direction loses the $O(1)$ or $O(p)$ overlap and drops to $O(p^2)$, placing it under the exact same bounded norm estimate as the $|n| \ge 2$ channels. Consequently, a second bound state in $n = -1, 0, +1$ requires a finite depth bounded away from zero, and for all sufficiently small $v > 0$ the total bound-state count below $-D$ is **exactly three**.

# Scope {#sec.scope}

The exact three-state count and spin-channel logarithmic split apply at quartic criticality $\alpha_R^2 = 2D$ with $D > 0$ for nonzero bounded nonnegative radial potentials with rapid decay, and only for sufficiently small coupling $v > 0$. Higher excited thresholds and the subcritical regime $\alpha_R^2 < 2D$ lie outside the scope of this work. For comparison, the full analysis also establishes that once $\alpha_R^2 > 2D$ places the energy minimum on the supercritical ring $p_0 > 0$, every angular channel collapses algebraically as $\varepsilon_j(v) \sim c_j v^2$.

# Verification {#sec.verify}

The full Hilbert-space reduction, uniform Bessel bounds, and asymptotic proofs appear in the research paper. Five core algebraic, inner-product compression, and differential identities are formalized in Lean 4 on Mathlib (`lean/RashbaDot/Core.lean`, compiling with zero `sorry` and standard axioms only, matched against statement file `lean/Challenge.lean`), and an independent pure-NumPy/mpmath suite (`code/`) illustrates the scaling laws at critical and supercritical coupling.

# Concluding remarks {#sec.conclusion}

Tuning the Rashba-Zeeman dot to quartic criticality turns the infinite weak-coupling ladder of the Rashba ring into a finite three-state doublet-plus-singlet spectrum, while leaving a measurable spin-projector imprint between the two logarithmic partners $j = +1/2$ and $j = -3/2$.

# Acknowledgements {#sec.ack .unnumbered}

We are grateful to A. V. Chaplik and L. I. Magarill, whose discovery of an infinite angular ladder of weak-coupling bound states in a short-range Rashba well at zero Zeeman field in *Bound states in a two-dimensional short-range potential induced by the spin-orbit interaction* [CM06], and J. Arazy and L. Zelenko, whose virtual-eigenvalue analysis of higher-order operators in *Virtual eigenvalues of the high order Schrödinger operator II* [AZ05], led us to the quartic-criticality spin-channel splitting studied in this work.

# Use of AI {#sec.ai .unnumbered}

Gemini (Google), ChatGPT (OpenAI), Grok (xAI) and Qwen (Alibaba) were used in December 2026, under the author's direction, for drafting, figures and checks.

# Read the research paper {#sec.read .unnumbered}

*Three-State Weak-Coupling Count and Spin-Channel Logarithmic Splitting at Quartic Criticality, and Supercritical Ring Comparison, in the 2D Radial Rashba-Zeeman Quantum Dot*, Michaël Perreault. Research paper, version 1.0, 2026-12-30 (in the same archive as this text). It contains the full proofs, the Lean 4 formalization, and the numerical verification scripts.

# References {#sec.refs .unnumbered}

- **[AZ05]** J. Arazy, L. Zelenko, *Virtual eigenvalues of the high order Schrödinger operator II*, ESI Preprint **1706** (2005).
- **[CM06]** A. V. Chaplik, L. I. Magarill, *Bound states in a two-dimensional short-range potential induced by the spin-orbit interaction*, Phys. Rev. Lett. **96** (2006), 126402, doi:10.1103/PhysRevLett.96.126402, arXiv:cond-mat/0510271.
- **[Sim76]** B. Simon, *The bound state of weakly coupled Schrödinger operators in one and two dimensions*, Ann. Physics **97** (1976), no. 2, 279-288, doi:10.1016/0003-4916(76)90038-5.
