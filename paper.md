---
title: "Three-State Weak-Coupling Count and Spin-Channel Logarithmic Splitting at Quartic Criticality, and Supercritical Ring Comparison, in the 2D Radial Rashba-Zeeman Quantum Dot"
author: "Michaël Perreault"
description: "At quartic criticality, we prove a three-way angular-momentum trichotomy, spin-channel logarithmic splitting, and an exact three-state weak-coupling bound-state count for the 2D radial Rashba-Zeeman quantum dot; at supercritical coupling, every channel collapses algebraically on the ring."
date: "2026-12-31"
format: "article"
toc: false
mainfont: "Latin Modern Roman"
mainfontoptions: "SmallCapsFont=Latin Modern Roman Caps"
sansfont: "Latin Modern Sans"
monofont: "Latin Modern Mono"
greekfont: "cmunrm.otf"
greekfontoptions: "BoldFont=cmunbx.otf,ItalicFont=cmunti.otf,BoldItalicFont=cmunbi.otf"
header_footer_policy: "all"
footer: "© 2026 Michaël Perreault · CC BY 4.0"
pageof: true
date_footer: "YYYY-MM-DD"
header_title: "2D Rashba-Zeeman dot at quartic criticality"
header-includes:
  - |
    ```{=latex}
    \usepackage{float}\floatplacement{figure}{H}
    \usepackage{needspace}
    \numberwithin{theorem}{section}\numberwithin{lemma}{section}
    \makeatletter\AtBeginDocument{\let\c@corollary\c@theorem\let\thecorollary\thetheorem}\makeatother
    ```
---

Michaël Perreault, ORCID 0009-0003-0017-7658, Independent researcher.

**Abstract.** We determine the weak-coupling discrete spectrum at quartic criticality ($\alpha_R^2 = 2D$) and in the supercritical ring regime ($\alpha_R^2 > 2D$) for the two-dimensional radial Rashba-Zeeman quantum dot $H(v) = (-\Delta - v U(r))I_2 + \alpha_R(-i\sigma_y\partial_x + i\sigma_x\partial_y) + D\sigma_z$ on $L^2(\mathbb{R}^2;\mathbb{C}^2)$ with $D > 0$, $\alpha_R \in \mathbb{R}\setminus\{0\}$, and nonzero bounded nonnegative radial $U \ge 0$ satisfying $\int_0^\infty (1+r^2)U(r)r\,dr < \infty$ (moments $M_l = \int_0^\infty r^{l+1}U(r)\,dr$). Under $\int_0^\infty (1+r^6)U(r)r\,dr < \infty$ at quartic criticality $\alpha_R^2 = 2D$ ($c = 1/(2D)$), radial Hankel Birman-Schwinger reduction establishes a three-way trichotomy across $n = j + 1/2 \in \mathbb{Z}$: $n = 0$ ($j = -1/2$) collapses algebraically as $\varepsilon/v^2 \to \pi^2 M_0^2/(16c)$; the doublet $n = \pm 1$ exhibits strict spin-dependent logarithmic splitting $v\ln(1/\varepsilon_n) \to 4c/L_n$ with $L_- = M_2/4$ ($j = -3/2$) and $L_+ = M_2/4 + M_0/(2D) > L_-$ ($j = +1/2$); and all $|n| \ge 2$ satisfy a uniform $O(1)$ threshold bound giving $v_c(j) > 0$. Orthogonal-complement compression proves that $H(v)$ has exactly three bound states below $-D$ for all sufficiently small $v > 0$. For $\alpha_R^2 > 2D$, every angular channel collapses algebraically as $\varepsilon_j(v) \sim c_j v^2$ on the ring $p_0 = \sqrt{\alpha_R^2/4 - D^2/\alpha_R^2} > 0$. Five core algebraic, compression, and differential identities are formalized in Lean 4 and verified by `leanchecker`, alongside pure-NumPy/mpmath illustrations.

**Keywords.** Rashba spin-orbit coupling, Zeeman splitting, quartic criticality, Birman-Schwinger operator, weak-coupling bound states, radial quantum dot.

**MSC 2020.** 81Q10, 35P15, 35J47, 47A75.

*Version 1.0.1, 2026-12-31. DOI: [10.5281/zenodo.25822290](https://doi.org/10.5281/zenodo.25822290). Preprint. CC BY 4.0.*

# Introduction {#sec.intro}

Two-dimensional semiconductor quantum dots combining Rashba spin-orbit coupling and a perpendicular Zeeman field are governed by the matrix Schrödinger operator
$$H(v) := H_0 - v U(r) I_2, \qquad H_0 := (-\Delta) I_2 + \alpha_R(-i\sigma_y\partial_x + i\sigma_x\partial_y) + D\sigma_z,$$
acting on $L^2(\mathbb{R}^2;\mathbb{C}^2)$, where $\sigma_x,\sigma_y,\sigma_z$ are the standard Pauli matrices, $D > 0$ is the Zeeman half-splitting, $\alpha_R \in \mathbb{R}\setminus\{0\}$ is the Rashba parameter, $v > 0$ is the coupling strength, and $U(r) \ge 0$ is a radial potential of radius variable $r = \sqrt{x^2 + y^2}$. Throughout this paper we assume $U \in L^\infty((0,\infty))$ is nonzero, nonnegative, and satisfies $\int_0^\infty (1 + r^2)\, U(r)\, r\,dr < \infty$ (with moments $M_l := \int_0^\infty r^{l+1} U(r)\,dr$), strengthening this to $\int_0^\infty (1 + r^6)\, U(r)\, r\,dr < \infty$ for the quartic-criticality results (Theorems \ref{thm.trichotomy} and \ref{thm.count}).
Canonical examples include the smooth Pöschl-Teller well $U(r) = \mathrm{sech}^2 r$ (with $M_0 = \ln 2$ and $M_2 = \frac{9}{8}\zeta(3)$) and the Gaussian well $U(r) = e^{-r^2}$ (with $M_0 = M_2 = 1/2$).

In the absence of spin-orbit and Zeeman couplings ($D = 0$, $\alpha_R = 0$, decoupling into two spin copies of $-\Delta - vU$), a shallow two-dimensional short-range well always produces an exponentially weak bound state of order $\exp(-C/v)$ in each spin copy [Sim76] (see [Kla77] for the analogous one-dimensional power-law regime). At zero Zeeman field ($D = 0$, $\alpha_R \neq 0$), Chaplik and Magarill [CM06] discovered that the Rashba ring minimum $p_0 = |\alpha_R|/2$ produces an infinite angular ladder of weak-coupling bound states, one in each half-integer total angular momentum channel $j \in \mathbb{Z} + 1/2$, with algebraic binding $\varepsilon_j(v) \sim c_j v^2$. Brüning, Geyler, and Pankrashkin [BGP07] established general weak-coupling counting criteria in terms of the Fourier transform of the potential restricted to the dispersion minimum set. In the scalar fourth-order setting $(-\Delta)^2 - vV$ in dimension two, Arazy and Zelenko [AZ05] analyzed virtual eigenvalues, finding one algebraic channel and, in the radial case, symmetric logarithmic channels without spinor asymmetry.

A literature search conducted on 30 December 2026 across arXiv, Crossref, Zenodo, GitHub, Hexagon, and the static Lean Zulip archive through 25 October 2026 (with OpenAlex returning HTTP 429 rate-limit errors during automated queries, and MathSciNet, zbMATH, and Google Scholar not separately queried) found no prior proof of the exact three-state weak-coupling count or the explicit spin-channel logarithmic splitting at quartic criticality $\alpha_R^2 = 2D$.

To state our main theorems, decompose $L^2(\mathbb{R}^2;\mathbb{C}^2)$ into total angular momentum subspaces labeled by $j = m + 1/2 \in \mathbb{Z} + 1/2$, or equivalently by the integer index $n := m + 1 = j + 1/2 \in \mathbb{Z}$, and denote by $H_n(v)$ the restriction of $H(v)$ to channel $n$ (corresponding to $m = n - 1$) and by $H_{0,n} := H_n(0)$ the free channel operator. Let $E_{\mathrm{edge}} := \inf \sigma_{\mathrm{ess}}(H_0)$, and for $E < E_{\mathrm{edge}}$ write $\varepsilon := E_{\mathrm{edge}} - E > 0$ and define the channel critical coupling $v_c(j) := \inf\{v > 0 : \sigma_{\mathrm{disc}}(H_n(v)) \cap (-\infty, E_{\mathrm{edge}}) \neq \emptyset\}$. At quartic criticality $\alpha_R^2 = 2D$, we have $E_{\mathrm{edge}} = -D$ and lower-band quartic curvature constant $c := 1/(2D)$.

```{=latex}
\begin{theorem}[Three-way angular-momentum trichotomy and spin-channel logarithmic splitting]\label{thm.trichotomy}
Assume $D > 0$, $\alpha_R^2 = 2D$, and $U \in L^\infty((0,\infty))$ is nonzero and nonnegative with $\int_0^\infty (1+r^6)U(r)r\,dr < \infty$. Set $c := 1/(2D)$ and $n := j + 1/2 \in \mathbb{Z}$. Then $\sigma_{\mathrm{ess}}(H(v)) = [-D,\infty)$ for all $v \ge 0$, and the discrete ground-state energy $E_n(v) = -D - \varepsilon_n(v)$ and critical coupling $v_c(j)$ obey the following trichotomy:
\begin{enumerate}[label=(\arabic*)]
\item \emph{Algebraic central channel ($n = 0$, $j = -1/2$):} $v_c(-1/2) = 0$ and
\[\lim_{v \to 0^+} \frac{\varepsilon_0(v)}{v^2} = \frac{\pi^2 M_0^2}{16c} = \frac{\pi^2 D M_0^2}{8}.\]
\item \emph{Spin-split logarithmic doublet ($n = \pm 1$, i.e., $j = +1/2$ and $j = -3/2$):} $v_c(+1/2) = v_c(-3/2) = 0$ with exact exponential rates
\[\begin{aligned}
\lim_{v \to 0^+} v \ln\!\left(\frac{1}{\varepsilon_n(v)}\right) &= \frac{4c}{L_n}, \\
L_- := \frac{M_2}{4} \;\;(j = -3/2), \qquad L_+ &:= \frac{M_2}{4} + \frac{\alpha_R^2 M_0}{4D^2} = \frac{M_2}{4} + \frac{M_0}{2D} \;\;(j = +1/2).
\end{aligned}\]
In particular, $L_+ > L_-$ strictly for every nonzero $U \ge 0$, so the $j = +1/2$ state binds exponentially more strongly than the $j = -3/2$ state.
\item \emph{Uniformly gapped higher channels ($|n| \ge 2$):} there exists a constant $v_* > 0$, independent of $n$, such that $v_c(j) \in [v_*, \infty)$ for every $j$ with $|j + 1/2| \ge 2$.
\end{enumerate}
\end{theorem}
```

<!-- statement
id: thm-trichotomy
label: PROVED
-->

Combining the uniform threshold lower bound across all $|n| \ge 2$ with orthogonal-complement compression in the three critical channels $n \in \{-1, 0, +1\}$ fixes the exact weak-coupling multiplicity.

```{=latex}
\begin{theorem}[Exact three-state weak-coupling count]\label{thm.count}
Under the hypotheses of Theorem~\ref{thm.trichotomy}, there exists $v_0 > 0$ such that for every $v \in (0, v_0)$, the operator $H(v)$ possesses \emph{exactly three} bound states below $-D$ counting multiplicity: one simple eigenvalue in each of the three total angular momentum channels $j = -1/2$ ($n = 0$), $j = +1/2$ ($n = +1$), and $j = -3/2$ ($n = -1$), and zero eigenvalues below $-D$ in all channels $|n| \ge 2$.
\end{theorem}
```

<!-- statement
id: thm-count
label: PROVED
-->

To contrast quartic criticality with the supercritical Mexican-hat regime, we analyze $\alpha_R^2 > 2D$, where the minimum of the lower band lifts onto a circle of nonzero radius.

```{=latex}
\begin{theorem}[Supercritical Mexican-hat ring comparison]\label{thm.ring}
Assume $D > 0$, $\alpha_R^2 > 2D$, and $U \in L^\infty((0,\infty))$ is nonzero and nonnegative with $\int_0^\infty (1+r^2)U(r)r\,dr < \infty$. Then $\sigma_{\mathrm{ess}}(H(v)) = [E_{\mathrm{edge}}, \infty)$ with
\[E_{\mathrm{edge}} = -\frac{\alpha_R^2}{4} - \frac{D^2}{\alpha_R^2} < -D, \qquad p_0 := \sqrt{\frac{\alpha_R^2}{4} - \frac{D^2}{\alpha_R^2}} > 0.\]
Moreover, for every angular channel $j = m + 1/2 \in \mathbb{Z} + 1/2$, we have $v_c(j) = 0$ and the ground-state binding energy $\varepsilon_j(v) := E_{\mathrm{edge}} - E_j(v)$ (where $E_j(v) := \inf\sigma(H_{j+1/2}(v))$) collapses algebraically:
\[\lim_{v \to 0^+} \frac{\varepsilon_j(v)}{v^2} = c_j := \frac{\pi^2 \alpha_R^2 \|\Phi_m(p_0)\|^4}{4} > 0,\]
where $\Phi_m(p_0) \in L^2((0,\infty), r\,dr;\mathbb{C}^2)$ is the radial lower-band ket defined in \eqref{eq.ket}.
\end{theorem}
```

<!-- statement
id: thm-ring
label: PROVED
-->

Higher coupling thresholds ($v_2, v_3$) within $n \in \{-1, 0, +1\}$, subcritical coupling $\alpha_R^2 < 2D$, and sign-indefinite potentials are excluded from Theorems 1.1 to 1.3. Figure 1 displays the transition of the lower dispersion branch across the three regimes alongside the small-momentum scaling of the weighted radial ket norms.

![Lower dispersion $\lambda_-(p)$ across regimes for $D = 0.5$ (left) and small-momentum weighted ket norms $\|\Phi_{n-1}(p)\|$ for $U(r) = \mathrm{sech}^2 r$ at quartic criticality $\alpha_R^2 = 2D$ (right). At criticality, the minimum $(0,-D)$ is quartic and the angular channels separate cleanly into $O(1)$ ($n=0$), $O(p)$ with $L_+ > L_-$ ($n=\pm 1$), and $O(p^2)$ ($|n|\ge 2$).](figures/fig1_dispersion_trichotomy.png){width=96%}

<!-- audio-description
Figure 1 displays two side-by-side panels. Panel (a) plots the lower energy band lambda_-(p) versus momentum p on [0, 1.8] for D = 0.5: subcritical alpha_R = 0.6 rises quadratically from -0.5, quartic critical alpha_R = 1.0 stays flat near (0, -0.5), and supercritical alpha_R = 1.4 dips below -0.5 to a minimum at (p_0, E_edge). Panel (b) is a log-log plot of weighted radial ket norms against p on [10^-3, 1.2] for sech^2(r) at alpha_R^2 = 2D: n = 0 stays constant O(1), n = +1 and n = -1 decay linearly O(p) with n = +1 strictly above n = -1, and n = +2, -2 decay quadratically O(p^2).
-->

The paper is organized as follows. Section 2 establishes self-adjointness, Hilbert-Schmidt Birman-Schwinger compactness, the radial Hankel reduction, and the rational quartic dispersion bounds. Section 3 proves the uniform $|n| \ge 2$ threshold bound and the orthogonal-complement compression estimate for $n \in \{-1, 0, +1\}$. Section 4 proves Theorems 1.1 and 1.2, and Section 5 proves Theorem 1.3. Section 6 documents the Lean 4 formalization and pure-NumPy/mpmath verification.

# Radial Hankel decomposition and Birman-Schwinger reduction {#sec.hankel}

We first verify the operator domain, essential spectrum, and exact partial-wave unitary equivalence.

## Self-adjointness and Hilbert-Schmidt compactness {#sec.hankel.sa}

On $H^2(\mathbb{R}^2;\mathbb{C}^2)$, the free operator $H_0 = -\Delta I_2 + \alpha_R(-i\sigma_y\partial_x + i\sigma_x\partial_y) + D\sigma_z$ is a perturbation of the self-adjoint Laplacian $-\Delta I_2$ by a symmetric first-order differential operator. By the Fourier inequality $|\alpha_R| |p| \le \eta p^2 + \alpha_R^2/(4\eta)$ for every $\eta > 0$, the spin-orbit and Zeeman terms are infinitesimally $(-\Delta I_2)$-bounded. By the Kato-Rellich theorem [RS78], $H_0$ is self-adjoint on $H^2(\mathbb{R}^2;\mathbb{C}^2)$ and bounded below. With the unitary 2D Fourier transform $(\mathcal{F}\psi)(p) = \frac{1}{2\pi}\int_{\mathbb{R}^2} e^{-i p\cdot x}\psi(x)\,dx$, $H_0$ is unitarily equivalent to multiplication by
$$\widehat{H}_0(p) = \begin{pmatrix} p^2 + D & -i\alpha_R p e^{-i\varphi_p} \\ i\alpha_R p e^{i\varphi_p} & p^2 - D \end{pmatrix}, \qquad p = (p\cos\varphi_p, p\sin\varphi_p),$$
whose eigenvalues are $\lambda_{\pm}(p) = p^2 \pm \sqrt{D^2 + \alpha_R^2 p^2}$.

```{=latex}
\begin{lemma}[Compactness and essential spectrum]\label{lem.hs}
Let $D > 0$, $\alpha_R \in \mathbb{R}\setminus\{0\}$, and $U \in L^1(\mathbb{R}^2) \cap L^\infty(\mathbb{R}^2)$ with $U \ge 0$. Set $E_{\mathrm{edge}} := \inf_{p \ge 0} \lambda_-(p)$. For every $E < E_{\mathrm{edge}}$, the Birman-Schwinger operator
\[K(E) := U^{1/2} (H_0 - E)^{-1} U^{1/2}\]
is Hilbert-Schmidt (hence compact) and nonnegative on $L^2(\mathbb{R}^2;\mathbb{C}^2)$, and $\sigma_{\mathrm{ess}}(H(v)) = [E_{\mathrm{edge}}, \infty)$ for every $v \ge 0$.
\end{lemma}
```

<!-- statement
id: lem-hs
label: PROVED
-->

*Proof.* For $E < E_{\mathrm{edge}}$, $\lambda_\pm(p) - E \ge E_{\mathrm{edge}} - E > 0$ and $\|( \widehat{H}_0(p) - E I_2 )^{-1}\|_{\mathrm{HS}} \le C_E (1 + p^2)^{-1} \in L^2(\mathbb{R}^2)$. By Plancherel's theorem, the matrix integral kernel $G_E(x - y)$ of $(H_0 - E)^{-1}$ belongs to $L^2(\mathbb{R}^2;\mathbb{C}^{2\times 2})$. Applying Young's convolution inequality yields
$$\|K(E)\|_{\mathrm{HS}}^2 = \iint_{\mathbb{R}^2 \times \mathbb{R}^2} U(x)\,\|G_E(x-y)\|_{\mathrm{HS}}^2\,U(y)\,dx\,dy \le \|U\|_{L^\infty}\,\|G_E\|_{L^2}^2\,\|U\|_{L^1} < \infty.$$
Since $U^{1/2}(H_0 - E)^{-1/2}$ is compact (because $K(E)$ is compact and self-adjoint), $U$ is $H_0$-form-compact with relative bound zero, so Weyl's theorem yields $\sigma_{\mathrm{ess}}(H(v)) = \sigma_{\mathrm{ess}}(H_0) = [E_{\mathrm{edge}}, \infty)$ [Bir61, Sch61, RS78]. $\square$

By the Birman-Schwinger principle [Bir61, Sch61], for any $E < E_{\mathrm{edge}}$ and $v > 0$, the number of eigenvalues of $H(v)$ strictly below $E$ equals the number of eigenvalues of $K(E)$ strictly greater than $1/v$, counting multiplicity, and $E \in \sigma_{\mathrm{disc}}(H(v))$ if and only if $1/v \in \sigma_{\mathrm{disc}}(K(E))$.

## Radial Hankel channels and quartic dispersion {#sec.hankel.channels}

Decompose $L^2(\mathbb{R}^2;\mathbb{C}^2)$ into total angular momentum subspaces $J_z = -i\partial_\theta + \frac{1}{2}\sigma_z$ with eigenvalues $j = m + 1/2$ ($m \in \mathbb{Z}$, $n = m + 1 = j + 1/2$):
$$\psi(r,\theta) = \sum_{m \in \mathbb{Z}} \frac{1}{\sqrt{2\pi}} \begin{pmatrix} f_{m,1}(r) e^{im\theta} \\ f_{m,2}(r) e^{i(m+1)\theta} \end{pmatrix}, \qquad (f_{m,1}, f_{m,2}) \in L^2((0,\infty), r\,dr;\mathbb{C}^2).$$
Using the unitary Hankel transform $(\mathcal{H}_m f)(p) = \int_0^\infty J_m(pr) f(r) r\,dr$ on $L^2((0,\infty), r\,dr)$ and the Jacobi-Anger identity $e^{-i pr \cos(\theta - \varphi_p)} = \sum_{k\in\mathbb{Z}} (-i)^k J_k(pr) e^{ik(\theta - \varphi_p)}$, the 2D Fourier transform maps $\psi_m$ to
$$\widehat{\psi}_m(p,\varphi_p) = \frac{(-i)^m}{\sqrt{2\pi}} \begin{pmatrix} e^{im\varphi_p} (\mathcal{H}_m f_{m,1})(p) \\ -i e^{i(m+1)\varphi_p} (\mathcal{H}_{m+1} f_{m,2})(p) \end{pmatrix}.$$
Under this unitary transformation, $\widehat{H}_0(p)$ acts in each channel $m$ on $(\widetilde{f}_1, \widetilde{f}_2) := (\mathcal{H}_m f_{m,1}, \mathcal{H}_{m+1} f_{m,2})$ as the real symmetric matrix
$$A_0(p) = \begin{pmatrix} p^2 + D & -\alpha_R p \\ -\alpha_R p & p^2 - D \end{pmatrix}.$$
Let $s(p) := \sqrt{D^2 + \alpha_R^2 p^2}$. Diagonalizing $A_0(p)$ gives $A_0(p) = \lambda_-(p) P_-(p) + \lambda_+(p) P_+(p)$, where $P_\pm(p)$ are rank-one orthogonal projectors. Explicitly, $P_-(p) = v_-(p) v_-(p)^T$ with normalized eigenvector
$$v_-(p) = \frac{1}{\sqrt{2 s(p) (s(p) + D)}} \begin{pmatrix} \alpha_R p \\ s(p) + D \end{pmatrix}, \qquad |v_{-,1}(p)|^2 = \frac{1 - D/s(p)}{2}, \qquad v_{-,2}(p)^2 = \frac{1 + D/s(p)}{2}.$$
Because $U(r)$ is radial, $K(E)$ decomposes orthogonally as $\bigoplus_{m\in\mathbb{Z}} \mathcal{B}_m(E)$ on $\bigoplus_{m\in\mathbb{Z}} L^2((0,\infty), r\,dr;\mathbb{C}^2)$. For $E = E_{\mathrm{edge}} - \varepsilon$ ($\varepsilon > 0$), write $K_m(\varepsilon) := \mathcal{B}_m(E_{\mathrm{edge}} - \varepsilon)$, which splits into lower-band and upper-band pieces $K_m(\varepsilon) = K_m^-(\varepsilon) + K_m^+(\varepsilon)$:
$$K_m^-(\varepsilon) = \int_0^\infty \frac{p\,dp}{(\lambda_-(p) - E_{\mathrm{edge}}) + \varepsilon} \, |\Phi_m(p)\rangle\langle\Phi_m(p)|, \qquad K_m^+(\varepsilon) = \int_0^\infty \frac{p\,dp}{\lambda_+(p) - E_{\mathrm{edge}} + \varepsilon} \, |\Phi_m^+(p)\rangle\langle\Phi_m^+(p)|,$$
where the weighted radial lower-band ket is
```{=latex}
\begin{equation}\label{eq.ket}
\Phi_m(p)(r) := \sqrt{U(r)} \begin{pmatrix} v_{-,1}(p) J_m(pr) \\ v_{-,2}(p) J_{m+1}(pr) \end{pmatrix} \in L^2((0,\infty), r\,dr;\mathbb{C}^2),
\end{equation}
```
and $\Phi_m^+(p)$ has the analogous orthonormal upper-band spinor $v_+(p)$ with $\|v_+(p)\| = 1$. Since $\lambda_+(p) - E_{\mathrm{edge}} \ge \lambda_+(0) - (-D) = 2D$ when $\alpha_R^2 = 2D$ (and $\ge D - E_{\mathrm{edge}} > 2D$ when $\alpha_R^2 > 2D$), the upper-band operator satisfies
```{=latex}
\begin{equation}\label{eq.upper_bound}
0 \le K_m^+(\varepsilon) \le \frac{\|U\|_{L^\infty}}{2D} I \qquad \text{uniformly for all } m \in \mathbb{Z},\; \varepsilon > 0.
\end{equation}
```

```{=latex}
\begin{lemma}[Quartic dispersion bounds and projector weight]\label{lem.dispersion}
Assume $D > 0$ and $\alpha_R^2 = 2D$. Put $s(p) = \sqrt{D^2 + 2Dp^2}$ and $h(p) := \lambda_-(p) + D = p^2 + D - s(p)$. Then for all $p \in \mathbb{R}$,
\[h(p) = \frac{p^4}{p^2 + D + s(p)}, \qquad \frac{p^4}{2D + 2p^2} \le h(p) \le \frac{p^4}{2D}, \qquad \frac{1 - D/s(p)}{2} = \frac{D p^2}{s(p)(s(p) + D)}.\]
\end{lemma}
```

<!-- statement
id: lem-dispersion
label: PROVED
certificate: results/verify_identities.txt
-->

*Proof.* Multiplying $p^2 + D - s(p)$ by $(p^2 + D + s(p))/(p^2 + D + s(p))$ cancels $(p^2 + D)^2 - (D^2 + 2Dp^2) = p^4$. Since $D \le s(p) \le D + p^2$ for all $p \in \mathbb{R}$, the denominator satisfies $2D \le p^2 + D + s(p) \le 2D + 2p^2$, giving the two-sided rational bound. Rationalizing $(1 - D/s(p))/2 = (s(p)^2 - D^2)/(2s(p)(s(p)+D))$ yields the projector weight identity. (Verified formally in Lean 4 as `RashbaDot.quartic_dispersion_identity` and `RashbaDot.quartic_dispersion_bounds`.) $\square$

# Uniform higher-channel thresholds and compression bounds {#sec.uniform}

To ensure that only finitely many channels bind at weak coupling and that each exceptional channel traps at most one state, we establish uniform estimates across all $|n| \ge 2$ and on the codimension-one subspaces $\{G_n\}^\perp$ for $n \in \{-1, 0, +1\}$.

```{=latex}
\begin{lemma}[Uniform Bessel remainder estimates]\label{lem.bessel}
For every integer $m$ with $|m| \ge 1$ and every $x \ge 0$, $|J_m(x)| \le x$. Moreover, for every integer $n$ with $|n| \ge 2$ and every $x \ge 0$,
\[|J_n(x)| \le \frac{x^2}{2}.\]
\end{lemma}
```

<!-- statement
id: lem-bessel
label: PROVED
-->

*Proof of Lemma \ref{lem.bessel}.* From the integral representation $J_k(x) = \frac{i^k}{2\pi}\int_0^{2\pi} e^{-ix\cos\theta} e^{-ik\theta}\,d\theta$, orthogonality gives $\int_0^{2\pi} e^{-ik\theta}\,d\theta = 0$ for $|k| \ge 1$ and $\int_0^{2\pi} \cos\theta\,e^{-ik\theta}\,d\theta = 0$ for $|k| \ge 2$. Subtracting $1$ for $|m| \ge 1$ and $1 - ix\cos\theta$ for $|n| \ge 2$, then using $|e^{-iy} - 1| \le |y|$ and $|e^{-iy} - 1 + iy| \le y^2/2$ for $y \in \mathbb{R}$, gives $|J_m(x)| \le \frac{1}{2\pi}\int_0^{2\pi} x|\cos\theta|\,d\theta \le x$ and $|J_n(x)| \le \frac{1}{2\pi}\int_0^{2\pi} \frac{1}{2}x^2\cos^2\theta\,d\theta = \frac{x^2}{4} \le \frac{x^2}{2}$. $\square$

```{=latex}
\begin{lemma}[Uniform $O(1)$ threshold bound for $|n| \ge 2$]\label{lem.higher}
Assume the hypotheses of Theorem~\ref{thm.trichotomy}. Fix any $\delta > 0$ (for instance $\delta = 1$) and set $b := (2D + 2\delta^2)^{-1}$. Then there exists a finite constant $M_{\mathrm{unif}} > 0$, independent of $n$ and $\varepsilon$, such that for every integer $n$ with $|n| \ge 2$ and every $\varepsilon > 0$,
\[\|K_{n-1}(\varepsilon)\| \le M_{\mathrm{unif}}.\]
Consequently, $v_c(j) \ge 1/M_{\mathrm{unif}} > 0$ uniformly over all $|n| = |j + 1/2| \ge 2$. Furthermore, $v_c(j) < \infty$ for each fixed $j$.
\end{lemma}
```

<!-- statement
id: lem-higher
label: PROVED
-->

*Proof of Lemma \ref{lem.higher}.* For $|n| \ge 2$, we have $|n - 1| \ge 1$ and $|n| \ge 2$. Since $|v_{-,1}(p)| = \frac{|\alpha_R|p}{\sqrt{2s(p)(s(p)+D)}} \le \frac{|\alpha_R|p}{2D}$ and $|v_{-,2}(p)| \le 1$, Lemma \ref{lem.bessel} gives for every $p \ge 0$
$$\|\Phi_{n-1}(p)\|_{L^2((0,\infty),r\,dr;\mathbb{C}^2)}^2 \le \int_0^\infty U(r)\!\left(\frac{\alpha_R^2}{4D^2}(pr)^2 p^2 + \frac{1}{4}(pr)^4\right)r\,dr = C_{\mathrm{unif}}^2 p^4,$$
with $C_{\mathrm{unif}}^2 := \frac{\alpha_R^2}{4D^2} M_2 + \frac{1}{4} M_4 < \infty$ independent of $n$. Split the lower-band integral at $p = \delta$. For $p \in [0,\delta]$, Lemma \ref{lem.dispersion} ensures $h(p) \ge b p^4$. For any unit vector $x \in L^2((0,\infty),r\,dr;\mathbb{C}^2)$, Cauchy-Schwarz gives
$$\int_0^\delta \frac{p\,dp}{h(p)+\varepsilon} |\langle x, \Phi_{n-1}(p)\rangle|^2 \le \int_0^\delta \frac{C_{\mathrm{unif}}^2 p^5}{b p^4 + \varepsilon}\,dp \le \frac{C_{\mathrm{unif}}^2 \delta^2}{2b}.$$
On $p \in (\delta,\infty)$, the unitary Hankel transform gives $\int_\delta^\infty |\langle x, \Phi_{n-1}(p)\rangle|^2 p\,dp \le \|U\|_{L^\infty}$, while $(h(p)+\varepsilon)^{-1} \le h(\delta)^{-1}$. Combining with \eqref{eq.upper_bound} gives
$$\|K_{n-1}(\varepsilon)\| \le \frac{C_{\mathrm{unif}}^2 \delta^2}{2b} + \frac{\|U\|_{L^\infty}}{h(\delta)} + \frac{\|U\|_{L^\infty}}{2D} =: M_{\mathrm{unif}} < \infty,$$
uniformly in $|n| \ge 2$ and $\varepsilon > 0$. Hence for $0 < v < 1/M_{\mathrm{unif}}$, $\|v K_{n-1}(\varepsilon)\| < 1$ for every $\varepsilon > 0$ and every $|n| \ge 2$, proving $v_c(j) \ge 1/M_{\mathrm{unif}}$. To verify finiteness $v_c(j) < \infty$, since $U \ge 0$ is nonzero in $L^1((0,\infty),r\,dr)$, there exists $0 < r_1 < r_2$ such that $\int_{r_1}^{r_2} U(r) r\,dr > 0$; choosing a smooth cutoff $\chi \in C_c^\infty((0,\infty))$ equal to $1$ on $[r_1, r_2]$ and setting $\psi_m(r,\theta) = \frac{1}{\sqrt{2\pi}}(0, \chi(r) e^{i(m+1)\theta})^T$ gives $\langle \psi_m, (H_0 + D)\psi_m\rangle < \infty$ and $\langle \psi_m, U\psi_m\rangle > 0$, so $H_n(v)$ has spectrum below $-D$ for sufficiently large $v$. $\square$

Next, we compress the three critical channels $n \in \{-1, 0, +1\}$ onto codimension-one subspaces to exclude a second weak-coupling bound state in each channel. Define the leading radial ket vectors in $L^2((0,\infty),r\,dr;\mathbb{C}^2)$:
$$G_0(r) := \sqrt{U(r)}\begin{pmatrix} 0 \\ 1 \end{pmatrix}, \qquad G_{+1}(r) := \sqrt{U(r)}\begin{pmatrix} \frac{\alpha_R}{2D} \\ \frac{r}{2} \end{pmatrix}, \qquad G_{-1}(r) := \sqrt{U(r)}\begin{pmatrix} 0 \\ -\frac{r}{2} \end{pmatrix}.$$

```{=latex}
\begin{lemma}[Orthogonal-complement compression in $n \in \{-1, 0, +1\}$]\label{lem.compression}
Assume the hypotheses of Theorem~\ref{thm.trichotomy}. For each $n \in \{-1, 0, +1\}$:
\begin{enumerate}[label=(\arabic*)]
\item Writing $\Phi_{-1}(p) = G_0 + R_0(p)$ and $\Phi_{n-1}(p) = p G_n + R_n(p)$ ($n = \pm 1$), there exist constants $C_0, C_{\pm 1} > 0$ such that for all $p \in [0, 1]$,
\[\|R_0(p)\| \le C_0 p^2, \qquad \|R_{\pm 1}(p)\| \le C_{\pm 1} p^3.\]
\item For every unit vector $x \perp G_n$, the quadratic form $\langle x, K_{n-1}(\varepsilon) x\rangle$ is uniformly bounded above in $\varepsilon > 0$. By the Courant-Fischer min-max theorem, the second eigenvalue $\mu_2(K_{n-1}(\varepsilon))$ satisfies $\sup_{\varepsilon > 0} \mu_2(K_{n-1}(\varepsilon)) \le M_{\mathrm{comp}} < \infty$.
\end{enumerate}
\end{lemma}
```

<!-- statement
id: lem-compression
label: PROVED
-->

*Proof of Lemma \ref{lem.compression}.* For (1), expand $v_-(p)$ around $p = 0$ using $s(p) = \sqrt{D^2 + 2Dp^2}$:
$$|v_{-,1}(p)| \le \frac{|\alpha_R|p}{2D}, \qquad \left|v_{-,1}(p) - \frac{\alpha_R p}{2D}\right| \le C_v p^3, \qquad 0 \le 1 - v_{-,2}(p) \le \frac{p^2}{2D} \quad (p \ge 0),$$
where the last inequality follows from $1 - v_{-,2}(p)^2 = \frac{1 - D/s(p)}{2} = \frac{D p^2}{s(p)(s(p)+D)} \le \frac{p^2}{2D}$ and $v_{-,2}(p) > 1/\sqrt{2}$. Combining these with the integral-representation bounds $|J_0(x) - 1| \le x^2/2$, $|J_1(x)| \le x/2$, $|J_1(x) - x/2| \le x^3/6$, and $|J_2(x)| \le x^2/2$ yields $\|R_0(p)\| \le C_0 p^2$ (using $M_0, M_2, M_4 < \infty$) and $\|R_{\pm 1}(p)\| \le C_{\pm 1} p^3$ (using $M_0, M_2, M_4, M_6 < \infty$).

For (2), take $\delta = 1$ and $b = (2D + 2)^{-1}$. On $[0, 1]$, we have $\|R_n(p)\| \le \widetilde{C}_n p^2$ for all three $n \in \{-1, 0, +1\}$. For any unit vector $x \perp G_n$ and $p \in [0, 1]$, Lemma \ref{lem.dispersion} gives $b p^4 \le h(p)$, and the compression inequality (formalized in Lean 4 as `RashbaDot.uniform_compression`) gives
$$\frac{p |\langle x, \Phi_{n-1}(p)\rangle|^2}{\varepsilon + h(p)} \le \frac{\widetilde{C}_n^2 p}{b}.$$
Integrating over $p \in [0, 1]$ gives $\frac{\widetilde{C}_n^2}{2b}$, and adding the uniform $(1,\infty)$ and upper-band contributions $\frac{\|U\|_{L^\infty}}{h(1)} + \frac{\|U\|_{L^\infty}}{2D}$ bounds $\langle x, K_{n-1}(\varepsilon) x\rangle \le M_{\mathrm{comp}}$ uniformly in $\varepsilon > 0$ on the codimension-one subspace $\{G_n\}^\perp$. Min-max then yields $\mu_2(K_{n-1}(\varepsilon)) \le M_{\mathrm{comp}}$ for all $\varepsilon > 0$. $\square$

# Critical asymptotics, logarithmic splitting, and proof of Theorems 1.1 and 1.2 {#sec.asymptotics}

We now compute the exact leading small-$\varepsilon$ asymptotics of the top Birman-Schwinger eigenvalue $\mu_1(K_{n-1}(\varepsilon))$ in $n = 0$ and $n = \pm 1$.

## Exact asymptotics in $n = 0$ and $n = \pm 1$ {#sec.asymp.eval}

```{=latex}
\begin{lemma}[Leading Birman-Schwinger eigenvalues in $n \in \{-1, 0, +1\}$]\label{lem.evals}
Under the hypotheses of Theorem~\ref{thm.trichotomy}, with $c = 1/(2D)$, $L_- = M_2/4$, and $L_+ = M_2/4 + M_0/(2D)$:
\begin{enumerate}[label=(\arabic*)]
\item In channel $n = 0$ ($m = -1$), as $\varepsilon \to 0^+$,
\[\mu_1(K_{-1}(\varepsilon)) = \frac{\pi M_0}{4\sqrt{c\varepsilon}} + O\!\left(\ln\frac{1}{\varepsilon}\right).\]
\item In channels $n = \pm 1$ ($m = 0$ for $n = +1$, $m = -2$ for $n = -1$), as $\varepsilon \to 0^+$,
\[\mu_1(K_{n-1}(\varepsilon)) = \frac{L_n}{4c}\ln\!\left(\frac{1}{\varepsilon}\right) + O(1).\]
\end{enumerate}
\end{lemma}
```

<!-- statement
id: lem-evals
label: PROVED
-->

*Proof of Lemma \ref{lem.evals}.* Set $\delta = 1$, $b = (2D + 2)^{-1}$, and write $K_{n-1}(\varepsilon) = K_{n-1}^-(\varepsilon; [0,1]) + B_n(\varepsilon)$, where $\|B_n(\varepsilon)\| \le M_{\mathrm{tail}} := \frac{\|U\|_{L^\infty}}{h(1)} + \frac{\|U\|_{L^\infty}}{2D}$ is uniformly $O(1)$. Note from Lemma \ref{lem.dispersion} that $h(p) - c p^4 = -\frac{c p^4 (p^2 + s(p) - D)}{p^2 + D + s(p)}$ satisfies $0 \le c p^4 - h(p) \le C_h p^6$ on $[0, 1]$, so
$$0 \le \frac{1}{h(p) + \varepsilon} - \frac{1}{c p^4 + \varepsilon} \le \frac{C_h p^6}{(h(p)+\varepsilon)(c p^4+\varepsilon)} \le \frac{C_h p^6}{(b p^4 + \varepsilon)^2}.$$

*Case $n = 0$.* Put $e_0 := G_0 / \|G_0\|$, noting $\|G_0\|^2 = M_0 > 0$. Substituting $t = (c/\varepsilon)^{1/4} p$ and $u = t^2$ yields
$$\int_0^1 \frac{p\,dp}{c p^4 + \varepsilon} = \frac{1}{2\sqrt{c\varepsilon}}\int_0^{(c/\varepsilon)^{1/2}} \frac{du}{u^2 + 1} = \frac{\pi}{4\sqrt{c\varepsilon}} + O(1),$$
while $\int_0^1 \frac{p^7\,dp}{(bp^4 + \varepsilon)^2} = O(\ln(1/\varepsilon))$. Using $\Phi_{-1}(p) = G_0 + R_0(p)$ with $\|R_0(p)\| \le C_0 p^2$, the diagonal matrix element satisfies
$$\langle e_0, K_{-1}(\varepsilon) e_0\rangle = \int_0^1 \frac{p\,dp}{h(p)+\varepsilon}\!\left(M_0 + 2\mathrm{Re}\langle G_0, R_0(p)\rangle + \frac{|\langle G_0, R_0(p)\rangle|^2}{M_0}\right) + O(1) = \frac{\pi M_0}{4\sqrt{c\varepsilon}} + O\!\left(\ln\frac{1}{\varepsilon}\right),$$
because $\int_0^1 \frac{p^3\,dp}{bp^4+\varepsilon} = O(\ln(1/\varepsilon))$ and $\int_0^1 \frac{p^5\,dp}{bp^4+\varepsilon} = O(1)$. (Observe that the $p^3$ cross term is logarithmic rather than $O(1)$, which is still $o(\varepsilon^{-1/2})$.) For the upper bound, decompose any unit vector $x = \alpha e_0 + \beta y$ with unit $y \perp e_0$ and $|\alpha|^2 + |\beta|^2 = 1$. By Lemma \ref{lem.compression}, $\langle y, K_{-1}(\varepsilon) y\rangle \le M_{\mathrm{comp}}$, and for the off-diagonal cross term $\langle y, G_0\rangle = 0$ gives
$$|\langle e_0, K_{-1}(\varepsilon) y\rangle| \le \int_0^1 \frac{p\,dp}{h(p)+\varepsilon} \bigl(\|G_0\| + C_0 p^2\bigr) C_0 p^2 + M_{\mathrm{tail}} = O\!\left(\ln\frac{1}{\varepsilon}\right).$$
Therefore $\langle x, K_{-1}(\varepsilon) x\rangle \le |\alpha|^2\langle e_0, K_{-1}(\varepsilon) e_0\rangle + 2|\alpha||\beta|\,|\langle e_0, K_{-1}(\varepsilon) y\rangle| + |\beta|^2 M_{\mathrm{comp}} \le \frac{\pi M_0}{4\sqrt{c\varepsilon}} + O(\ln(1/\varepsilon))$. Since $\mu_1(K_{-1}(\varepsilon)) \ge \langle e_0, K_{-1}(\varepsilon) e_0\rangle$, part (1) follows.

*Case $n = \pm 1$.* Compute $\|G_n\|^2$ in $L^2((0,\infty),r\,dr;\mathbb{C}^2)$ using the orthogonality of the two spinor components:
$$\|G_{-1}\|^2 = \int_0^\infty U(r)\frac{r^2}{4}\,r\,dr = \frac{M_2}{4} = L_-, \qquad \|G_{+1}\|^2 = \int_0^\infty U(r)\left(\frac{\alpha_R^2}{4D^2} + \frac{r^2}{4}\right)r\,dr = \frac{\alpha_R^2 M_0}{4D^2} + \frac{M_2}{4} = \frac{M_0}{2D} + \frac{M_2}{4} = L_+.$$
Put $e_n := G_n / \|G_n\|$. By the fundamental theorem of calculus using $\frac{d}{dp}\bigl[\frac{1}{4c}\ln(\varepsilon + c p^4)\bigr] = \frac{p^3}{\varepsilon + c p^4}$ (formalized in Lean 4 inside `RashbaDot.log_channel_split`),
$$\int_0^1 \frac{p^3\,dp}{c p^4 + \varepsilon} = \frac{1}{4c}\ln\!\left(\frac{c + \varepsilon}{\varepsilon}\right) = \frac{1}{4c}\ln\!\left(\frac{1}{\varepsilon}\right) + O(1),$$
while $\int_0^1 \frac{p^9\,dp}{(bp^4+\varepsilon)^2} \le \frac{1}{b^2}\int_0^1 p\,dp = O(1)$. Using $\Phi_{n-1}(p) = p G_n + R_n(p)$ with $\|R_n(p)\| \le C_{\pm 1} p^3$, both the cross term $\int_0^1 \frac{p^5\,dp}{bp^4+\varepsilon} = O(1)$ and the squared remainder $\int_0^1 \frac{p^7\,dp}{bp^4+\varepsilon} = O(1)$ remain uniformly bounded as $\varepsilon \to 0^+$. Thus $\langle e_n, K_{n-1}(\varepsilon) e_n\rangle = \frac{L_n}{4c}\ln(1/\varepsilon) + O(1)$. For any unit vector $x = \alpha e_n + \beta y$ with unit $y \perp e_n$, Lemma \ref{lem.compression} bounds $\langle y, K_{n-1}(\varepsilon) y\rangle \le M_{\mathrm{comp}}$ and $|\langle e_n, K_{n-1}(\varepsilon) y\rangle| \le \int_0^1 \frac{p\,dp}{h(p)+\varepsilon}(p\|G_n\| + C_{\pm 1}p^3)C_{\pm 1}p^3 + M_{\mathrm{tail}} = O(1)$, yielding $\mu_1(K_{n-1}(\varepsilon)) = \frac{L_n}{4c}\ln(1/\varepsilon) + O(1)$. $\square$

*Proof of Theorems \ref{thm.trichotomy} and \ref{thm.count}.* By Lemma \ref{lem.hs}, $\sigma_{\mathrm{ess}}(H(v)) = [-D,\infty)$. For each channel $m = n - 1$, let $R_i := (H_{0,n} + D + \varepsilon_i)^{-1}$ ($i = 1, 2$); for $0 < \varepsilon_1 < \varepsilon_2$, the resolvent identity gives
$$K_m(\varepsilon_1) - K_m(\varepsilon_2) = (\varepsilon_2 - \varepsilon_1) U^{1/2} R_1 R_2 U^{1/2} \ge 0.$$
In norm, $\|K_m(\varepsilon_1) - K_m(\varepsilon_2)\| \le \|U\|_{L^\infty}|\varepsilon_2 - \varepsilon_1|/(\varepsilon_1\varepsilon_2)$ and $\|K_m(\varepsilon)\| \le \|U\|_{L^\infty}/\varepsilon$, so $\varepsilon \mapsto \mu_1(K_m(\varepsilon))$ is continuous on $(0,\infty)$ and vanishes as $\varepsilon \to \infty$. Moreover, if $\phi_2$ is a normalized eigenvector of $K_m(\varepsilon_2)$ for $\mu_1(K_m(\varepsilon_2)) > 0$, then $K_m(\varepsilon_2)\phi_2 = \mu_1(K_m(\varepsilon_2))\phi_2 \neq 0$ implies $U^{1/2}\phi_2 \neq 0$; because $R_1 R_2$ is strictly positive on $L^2((0,\infty),r\,dr;\mathbb{C}^2)$, $\langle \phi_2, (K_m(\varepsilon_1) - K_m(\varepsilon_2))\phi_2\rangle = (\varepsilon_2 - \varepsilon_1)\langle U^{1/2}\phi_2, R_1 R_2 U^{1/2}\phi_2\rangle > 0$, so $\mu_1(K_m(\varepsilon_1)) > \mu_1(K_m(\varepsilon_2))$ strictly whenever $\mu_1(K_m(\varepsilon_2)) > 0$. By Lemma \ref{lem.evals}, for each $n \in \{-1, 0, +1\}$, $\mu_1(K_{n-1}(\varepsilon)) \to +\infty$ as $\varepsilon \to 0^+$. Hence for every $v > 0$, there is a unique $\varepsilon_n(v) > 0$ with $v\,\mu_1(K_{n-1}(\varepsilon_n(v))) = 1$, giving ground-state energy $E_n(v) = -D - \varepsilon_n(v) < -D$ (since any lower energy $-D - \varepsilon'$ with $\varepsilon' > \varepsilon_n(v)$ would require $v\,\mu_1(K_{n-1}(\varepsilon')) \ge 1$, contradicting strict decrease) and proving $v_c(j) = 0$ for $n \in \{-1, 0, +1\}$. Solving $1/v = \mu_1(K_{-1}(\varepsilon_0(v))) = \frac{\pi M_0}{4\sqrt{c\varepsilon_0(v)}}(1 + o(1))$ gives $\varepsilon_0(v)/v^2 \to \pi^2 M_0^2/(16c)$. Solving $1/v = \frac{L_n}{4c}\ln(1/\varepsilon_n(v)) + O(1)$ gives $v\ln(1/\varepsilon_n(v)) = \frac{4c}{L_n} + O(v) \to \frac{4c}{L_n}$, with $L_+ > L_-$ because $M_0 > 0$ and $D > 0$ (`RashbaDot.log_channel_split`). Combining this with Lemma \ref{lem.higher} completes Theorem \ref{thm.trichotomy}.

Finally, choose $v_0 := \min(1/M_{\mathrm{unif}}, 1/M_{\mathrm{comp}}) > 0$. For every $v \in (0, v_0)$ and every $\varepsilon > 0$, Lemma \ref{lem.higher} implies $\|v K_{n-1}(\varepsilon)\| < 1$ for all $|n| \ge 2$ (zero eigenvalues below $-D$), while Lemma \ref{lem.compression} implies $v\,\mu_2(K_{n-1}(\varepsilon)) < 1$ for each $n \in \{-1, 0, +1\}$ (at most one eigenvalue below $-D$ per exceptional channel). Since each of $n \in \{-1, 0, +1\}$ has at least one eigenvalue $-D - \varepsilon_n(v) < -D$, $H(v)$ has exact bound-state multiplicity $3$ below $-D$ for all $v \in (0, v_0)$. This proves Theorem \ref{thm.count}. $\square$

For numerical illustration at quartic criticality ($D = 0.5$, $\alpha_R = 1.0$, $c = 1$), let $v_k(\varepsilon) := 1/\mu_k(K_{n-1}(\varepsilon))$ denote the $k$-th Birman-Schwinger coupling threshold at binding $\varepsilon > 0$. Table 1 reports pure-NumPy/mpmath evaluations for $U(r) = \mathrm{sech}^2 r$ ($M_0 = \ln 2 \approx 0.693147$, $M_2 = \frac{9}{8}\zeta(3) \approx 1.352314$, $4c/L_+ \approx 3.878879$, $4c/L_- \approx 11.831572$), illustrating both the $n = 0$ square-root collapse and the $n = +1$ versus $n = -1$ logarithmic split, while $v_2(n=0, \varepsilon) > 2.78$ over the sampled range.

| $\varepsilon$ | $n=0$ norm. $v_1$ | $n=+1$: $v_1 \ln(1/\varepsilon)$ | $n=-1$: $v_1 \ln(1/\varepsilon)$ | $v_2(n=0)$ |
|---:|---:|---:|---:|---:|
| $10^{-5}$ | $1.0032$ | $4.1733$ | $11.3040$ | $2.919$ |
| $10^{-7}$ | $1.0003$ | $4.0980$ | $11.5246$ | $2.806$ |
| $10^{-9}$ | $1.0000$ | $4.0523$ | $11.6257$ | $2.785$ |
| $10^{-11}$ | $1.0000$ | $4.0222$ | $11.6805$ | $2.782$ |

: Convergence of the three critical channels $n \in \{0, +1, -1\}$ for $U(r) = \mathrm{sech}^2 r$, $D = 0.5$, $\alpha_R = 1.0$ (`results/verify_rashba_dot.txt`). Here $n=0$ norm. $v_1$ denotes $v_1 / (4\sqrt{c\varepsilon}/(\pi M_0))$; target limits are $1.0000$ ($n=0$), $4c/L_+ = 3.8789$ ($n=+1$), and $4c/L_- = 11.8316$ ($n=-1$).

Figure 2 visualizes the sharp separation between the zero-threshold channels $n \in \{-1, 0, +1\}$ and the uniformly gapped channels $|n| \ge 2$ on the same model potential.

![Critical weak-coupling thresholds for $U(r) = \mathrm{sech}^2 r$, $D = 0.5$, $\alpha_R = 1.0$: normalized $n=0$ ratio and finite positive $|n| = 2$ ($n = \pm 2$) thresholds (left), and spin-channel logarithmic splitting between $j = +1/2$ ($n = +1$, limit $4c/L_+ = 3.8789$) and $j = -3/2$ ($n = -1$, limit $4c/L_- = 11.8316$) (right).](figures/fig2_critical_thresholds.png){width=96%}

<!-- audio-description
Figure 2 has two side-by-side panels over binding energy epsilon from 10^-3 down to 10^-11 on a reversed logarithmic axis (eight orders of magnitude). Panel (a) shows the normalized n = 0 ratio converging to 1.0 while the plotted higher channels n = +2 and n = -2 stay flat at strictly positive couplings near 4.0 and 9.1. Panel (b) plots v_1(epsilon) ln(1/epsilon) for n = +1 converging toward 3.8789 and n = -1 converging toward 11.8316.
-->

This visual separation confirms numerically that the plotted $|n| = 2$ curves remain bounded well away from zero over eight orders of magnitude in binding energy, while both $n = \pm 1$ curves converge steadily toward their unequal spin-split logarithmic asymptotes $4c/L_+ = 3.8789$ and $4c/L_- = 11.8316$. At the single sampled binding energy $\varepsilon = 10^{-8}$, the higher-channel thresholds also stay bounded above zero at $v_1(n = -4) \approx 40.027$, $v_1(n = -3) \approx 22.426$, $v_1(n = -2) \approx 9.108$, $v_1(n = +2) \approx 4.001$, $v_1(n = +3) \approx 12.358$, and $v_1(n = +4) \approx 25.215$ (`results/verify_rashba_dot.txt`).

# Supercritical Mexican-hat ring comparison {#sec.ring}

We now prove Theorem \ref{thm.ring} for $\alpha_R^2 > 2D$.

```{=latex}
\begin{lemma}[Ring dispersion identity and non-vanishing ket]\label{lem.ring}
Let $D > 0$ and $\alpha_R^2 > 2D$, with $s(p) = \sqrt{D^2 + \alpha_R^2 p^2}$, $E_{\mathrm{edge}} = -\frac{\alpha_R^2}{4} - \frac{D^2}{\alpha_R^2}$, and $p_0 = \sqrt{\frac{\alpha_R^2}{4} - \frac{D^2}{\alpha_R^2}} > 0$. Then:
\begin{enumerate}[label=(\arabic*)]
\item For every $p \in \mathbb{R}$,
\[\lambda_-(p) - E_{\mathrm{edge}} = \frac{\bigl(s(p) - \alpha_R^2/2\bigr)^2}{\alpha_R^2} = \frac{\alpha_R^2 (p^2 - p_0^2)^2}{\bigl(s(p) + \alpha_R^2/2\bigr)^2} \ge 0,\]
with equality if and only if $|p| = p_0$, and Taylor expansion $\lambda_-(p) - E_{\mathrm{edge}} = \frac{4 p_0^2}{\alpha_R^2}(p - p_0)^2 + O(|p - p_0|^3)$ near $p = p_0$.
\item For every $m \in \mathbb{Z}$, $\|\Phi_m(p_0)\|_{L^2((0,\infty),r\,dr;\mathbb{C}^2)} > 0$ whenever $U \ge 0$ is nonzero in $L^1((0,\infty),r\,dr)$.
\end{enumerate}
\end{lemma}
```

<!-- statement
id: lem-ring
label: PROVED
certificate: results/verify_identities.txt
-->

*Proof.* Expanding $(s(p) - \alpha_R^2/2)^2 / \alpha_R^2 = (D^2 + \alpha_R^2 p^2)/\alpha_R^2 - s(p) + \alpha_R^2/4 = \lambda_-(p) - E_{\mathrm{edge}}$ proves the first equality (formalized in Lean 4 as `RashbaDot.ring_dispersion_identity`), and multiplying numerator and denominator by $(s(p) + \alpha_R^2/2)^2$ yields the second using $s(p)^2 - \alpha_R^4/4 = \alpha_R^2(p^2 - p_0^2)$. Evaluating $s(p_0) = \alpha_R^2/2$ and $p^2 - p_0^2 = 2p_0(p-p_0) + (p-p_0)^2$ gives $\lambda_-(p) - E_{\mathrm{edge}} = \frac{4p_0^2}{\alpha_R^2}(p - p_0)^2 + O(|p - p_0|^3)$.

For (2), note that $s(p_0) = \alpha_R^2/2 > D$, so $v_{-,2}(p_0)^2 = \frac{1 + D/s(p_0)}{2} > \frac{1}{2}$. Because $p_0 > 0$, the Bessel function $r \mapsto J_{m+1}(p_0 r)$ is real-analytic and not identically zero on $(0,\infty)$, so its zero set $\{r > 0 : J_{m+1}(p_0 r) = 0\}$ is discrete and has Lebesgue measure zero. Since $U \ge 0$ is nonzero in $L^1$, $\{r > 0 : U(r) > 0\}$ has positive measure, forcing $\int_0^\infty U(r) v_{-,2}(p_0)^2 |J_{m+1}(p_0 r)|^2 r\,dr > 0$ and hence $\|\Phi_m(p_0)\|^2 > 0$. $\square$

*Proof of Theorem \ref{thm.ring}.* By Lemma \ref{lem.hs} and Lemma \ref{lem.ring}(1), $\sigma_{\mathrm{ess}}(H(v)) = [E_{\mathrm{edge}}, \infty)$. Fix $m \in \mathbb{Z}$ ($j = m + 1/2$, $n = m + 1$) and choose $\delta \in (0, p_0/2)$. For $p \in [p_0 - \delta, p_0 + \delta]$, write $\Phi_m(p) = \Phi_m(p_0) + R_m^{\mathrm{ring}}(p)$. Since $v_-(p)$ is smooth and $|J_k'(x)| \le 1$, we have $\|R_m^{\mathrm{ring}}(p)\| \le C_m |p - p_0|$ (using $M_0, M_2 < \infty$). Near $p_0$, write $q := p - p_0$ and $\tilde{h}(p) := \lambda_-(p) - E_{\mathrm{edge}} = a_0 q^2 + O(|q|^3)$ with $a_0 := 4 p_0^2 / \alpha_R^2 > 0$. By Lemma \ref{lem.ring}(1), extending $\tilde{h}(p_0+q)/q^2$ continuously to $q = 0$ by $a_0$ yields a continuous strictly positive function on $[-\delta, \delta]$ (so $\tilde{h}(p) \ge k_0 q^2$ for some $k_0 > 0$, and with $k' := \min(k_0, a_0) > 0$, the reciprocal difference obeys $|\frac{1}{\tilde{h}(p)+\varepsilon} - \frac{1}{a_0 q^2+\varepsilon}| \le C |q|^3 / (\varepsilon + k' q^2)^2$, whose integral over $[-\delta,\delta]$ is $O(\ln(1/\varepsilon))$). Outside $[p_0-\delta, p_0+\delta]$ on $p \ge 0$, continuity of $\lambda_-$ and $\lambda_-(p) \to \infty$ as $p \to \infty$ ensure $\inf_{p \ge 0,\; |p - p_0| \ge \delta} \tilde{h}(p) > 0$, so Hankel unitarity bounds the tail and upper-band contributions uniformly as $O(1)$. Computing the quadratic resonance integral gives
$$\int_{p_0 - \delta}^{p_0 + \delta} \frac{p\,dp}{a_0(p - p_0)^2 + \varepsilon} = \frac{\pi p_0}{\sqrt{a_0 \varepsilon}} + O(1) = \frac{\pi |\alpha_R|}{2\sqrt{\varepsilon}} + O(1),$$
where $p_0$ cancels identically via $p_0/\sqrt{a_0} = |\alpha_R|/2$. Applying the same rank-one decomposition and orthogonal-complement bound on $\{\Phi_m(p_0)\}^\perp$ using $\tilde{h}(p) \ge k_0 q^2$ (the cross term $|q|/(\varepsilon + k_0 q^2)$ integrates to $O(\ln(1/\varepsilon)) = o(\varepsilon^{-1/2})$, while the $\{\Phi_m(p_0)\}^\perp$ compression contributes $O(1)$ because $q^2/(k_0 q^2 + \varepsilon) \le 1/k_0$) yields
$$\mu_1(K_m(\varepsilon)) = \frac{\pi |\alpha_R|\,\|\Phi_m(p_0)\|^2}{2\sqrt{\varepsilon}} + O\!\left(\ln\frac{1}{\varepsilon}\right) \qquad (\varepsilon \to 0^+).$$
Since $\|\Phi_m(p_0)\|^2 > 0$ by Lemma \ref{lem.ring}(2), applying the same resolvent-identity strict monotonicity and continuity argument as in the proof of Theorem \ref{thm.trichotomy} and solving $v\,\mu_1(K_m(\varepsilon_j(v))) = 1$ yields $v_c(j) = 0$ and $\varepsilon_j(v)/v^2 \to c_j = \pi^2 \alpha_R^2 \|\Phi_m(p_0)\|^4 / 4 > 0$ for every $j \in \mathbb{Z} + 1/2$. $\square$

Table 2 and Figure 3 illustrate this quadratic ring collapse at $D = 0.5$, $\alpha_R = 1.5$ ($p_0 = \sqrt{65}/12 \approx 0.671855$, $E_{\mathrm{edge}} = -97/144 \approx -0.673611$) across six channels $j \in \{-5/2, -3/2, -1/2, +1/2, +3/2, +5/2\}$ (with five channels plotted in Figure 3(a)), in sharp contrast with the three-channel plateau at quartic criticality.

| $m$ | $j$ | $\|\Phi_m(p_0)\|^2$ | $c_j$ | $v_1(10^{-9})/\sqrt{10^{-9}/c_j}$ |
|---:|---:|---:|---:|---:|
| $-3$ | $-5/2$ | $0.00882027$ | $0.00043190$ | $0.99989$ |
| $-2$ | $-3/2$ | $0.06924070$ | $0.02661615$ | $1.00001$ |
| $-1$ | $-1/2$ | $0.37498419$ | $0.78063529$ | $1.00004$ |
| $0$ | $+1/2$ | $0.20045125$ | $0.22306929$ | $1.00004$ |
| $1$ | $+3/2$ | $0.03383678$ | $0.00635624$ | $0.99996$ |
| $2$ | $+5/2$ | $0.00419779$ | $0.00009783$ | $0.99975$ |

: Supercritical ring collapse verification for $U(r) = \mathrm{sech}^2 r$, $D = 0.5$, $\alpha_R = 1.5$ (`results/verify_rashba_dot.txt`). Every angular channel collapses algebraically to its predicted rate $c_j$.

Figure 3 contrasts this all-channel supercritical collapse with the sampled critical channel count at $\varepsilon = 10^{-8}$.

![Supercritical ring collapse across five channels for $\alpha_R = 1.5 > \sqrt{2D}$ (left) and sampled critical channel count at $\varepsilon = 10^{-8}$ across $|n| \le 5$ for $\alpha_R^2 = 2D$, $D = 0.5$ (right), together with the numerical estimate $v_2(0, 10^{-8}) \approx 2.79$. Exact multiplicity three holds on $0 < v < v_0$ as proved in Theorem 1.2.](figures/fig3_ring_comparison.png){width=96%}

<!-- audio-description
Figure 3 shows two side-by-side panels. Panel (a) plots the supercritical ratio v_1(epsilon)/sqrt(epsilon/c_j) for alpha_R = 1.5 across five channels j in {-5/2, -3/2, -1/2, +1/2, +3/2} on [10^-4, 10^-9], all converging to 1.0. Panel (b) displays the sampled critical first-threshold channel count at epsilon = 10^-8 across |n| <= 5 versus potential depth v on [0, 10], staying at 3 on the half-open interval v_1(-1, 10^-8) < v <= v_1(+2, 10^-8) approx 4.001 (including v_1(+2, 10^-8) under strict v > v_t), past the separate dashed v_2(0, 10^-8) approx 2.79 marker.
-->

This visual comparison contrasts the arbitrarily weak supercritical ring binding ($v_c(j) = 0$ for every angular channel) with the sampled critical first-threshold count at $\varepsilon = 10^{-8}$ across $|n| \le 5$, which equals three on the half-open interval $v_1(-1, 10^{-8}) < v \le v_1(+2, 10^{-8}) \approx 4.001$ alongside the separate $n = 0$ second-threshold marker $v_2(0, 10^{-8}) \approx 2.79$. Exact weak-coupling multiplicity three for $0 < v < v_0$ follows from Theorem 1.2 rather than from this sampled plot.

# Formalization and numerical verification {#sec.verification}

To separate the finite algebraic and functional-analytic inequalities from the Hilbert-space Birman-Schwinger assembly, we formalize five core theorems in Lean 4 on Mathlib v4.36.0 (`lean/RashbaDot/Core.lean`, statement boundary `lean/Challenge.lean`):

1. `RashbaDot.quartic_dispersion_identity`: exact rationalized quartic dispersion $h(p) = p^4/(p^2 + D + s(p))$.
2. `RashbaDot.quartic_dispersion_bounds`: two-sided bounds $\frac{p^4}{2D + 2p^2} \le h(p) \le \frac{p^4}{2D}$ and the upper spin-projector weight identity $\frac{1 - D/s}{2} = \frac{Dp^2}{s(s+D)}$.
3. `RashbaDot.uniform_compression`: the complex inner-product-space bound $p\|\langle x, F\rangle\|^2 / (\varepsilon + h) \le C^2 p \|x\|^2 / b$ for $F = a G + R$, $x \perp G$, $\|R\| \le C p^2$, and $b p^4 \le h$.
4. `RashbaDot.log_channel_split`: strict rate ordering $M_2/4 < M_2/4 + M_0/(2D)$ and the exact derivative $\frac{d}{dp}\bigl[\frac{1}{4c}\ln(\varepsilon + c p^4)\bigr] = \frac{p^3}{\varepsilon + c p^4}$.
5. `RashbaDot.ring_dispersion_identity`: the supercritical algebraic square identity $\lambda_-(p) - E_{\mathrm{edge}} = (s(p) - \alpha_R^2/2)^2/\alpha_R^2$.

The Hilbert-space Kato-Rellich self-adjointness, Hilbert-Schmidt compactness (Lemma \ref{lem.hs}), Jacobi-Anger Bessel remainder bounds (Lemma \ref{lem.bessel}), and Courant-Fischer min-max step (Lemma \ref{lem.compression}) are proved analytically in Sections 2 to 5 rather than in Lean. Independently, `code/verify_rashba_dot.py` provides numerical illustrations at critical and supercritical coupling: it evaluates sampled algebraic and moment identities at 50 working digits in `mpmath` (to tolerances $10^{-44}$ and $10^{-45}$), cross-checks the pure-NumPy Bessel evaluator against `mpmath.besselj` at seven sample arguments per order to maximum error $1.42 \times 10^{-16}$, computes IEEE-754 double-precision spectral quadratures illustrating Theorems \ref{thm.trichotomy} and \ref{thm.count} on $U(r) = \mathrm{sech}^2 r$ and $U(r) = e^{-r^2}$ (including $v_2 > 2.0$ in all three critical channels), and illustrates Theorem \ref{thm.ring} across six channels $m \in \{-3, \dots, 2\}$ at $\alpha_R = +1.5$ alongside a sign-invariance check at $m = 0$, $\varepsilon = 10^{-9}$ for $\alpha_R = \pm 1.5$. No subcritical spectrum is tested numerically.

# Concluding remarks {#sec.concluding}

We have shown that tuning the two-dimensional radial Rashba-Zeeman quantum dot to quartic criticality $\alpha_R^2 = 2D$ ($D > 0$) reduces the infinite weak-coupling angular ladder of the zero-field Rashba ring to an exact count of three bound states below $-D$. The mechanism rests on three complementary pieces: the $p^4/(2D)$ bottom curvature separates the Bessel $J_0$, $J_{\pm 1}$, and $|n| \ge 2$ asymptotics into algebraic, logarithmic, and uniformly gapped channels; the linear Rashba spin-up amplitude $\alpha_R p/(2D)$ pairs exclusively with $J_0$ in channel $n = +1$ ($j = +1/2$) to increase its logarithmic weight $L_+ = M_2/4 + M_0/(2D)$ strictly above $L_- = M_2/4$ (hence lowering its rate $4c/L_+$ below $4c/L_-$); and orthogonal-complement compression onto $\{G_n\}^\perp$ forces a positive coupling threshold above the ground state in every exceptional channel.

These results are scoped strictly to quartic criticality $\alpha_R^2 = 2D$ ($D > 0$) and supercritical ring coupling $\alpha_R^2 > 2D$ for bounded nonnegative rapidly decaying radial potentials in the small-coupling regime $v \to 0^+$. Subcritical coupling $\alpha_R^2 < 2D$, higher excited threshold curves $v_2, v_3$, and non-radial or sign-changing potentials lie outside the scope of the present theorems.

# Code and data {#sec.code}

The code and data are archived at https://github.com/mik-tf/rashba-zeeman-dot-2d-quartic-three-states (DOI: 10.5281/zenodo.25822290).

Verification uses exact rational polynomial checks over $\mathbb{Q}$ (`code/verify_identities.py`, generating `results/verify_identities.txt`), pure NumPy and `mpmath` numerical illustrations with zero SciPy dependency (`code/verify_rashba_dot.py`, generating `results/verify_rashba_dot.txt`), `matplotlib` for figure generation (`code/make_figures.py`), and Lean 4 v4.36.0 with Mathlib (`lean/RashbaDot/Core.lean`, `lean/Challenge.lean`, `lean/AxiomsCheck.lean`), verified via `lake build`, `lake env lean AxiomsCheck.lean` (confirming standard axioms `[propext, Classical.choice, Quot.sound]` only), `ulimit -s unlimited && lake env leanchecker RashbaDot.Core`, and `lean-challenge-check`. All commands can be replayed via `Makefile` (`make verify-sums`, `make -B check`, `make figures`, `make pdf`, `make lean`).

# Acknowledgements {#sec.ack .unnumbered}

We are grateful to A. V. Chaplik and L. I. Magarill, whose discovery of an infinite weak-coupling angular ladder in a short-range Rashba well at zero Zeeman field in *Bound states in a two-dimensional short-range potential induced by the spin-orbit interaction* [CM06], and J. Arazy and L. Zelenko, whose virtual-eigenvalue analysis of higher-order Schrödinger operators in *Virtual eigenvalues of the high order Schrödinger operator II* [AZ05], led us to the quartic-criticality trichotomy and spin-channel splitting proved here.

# Use of AI {#sec.ai .unnumbered}

Gemini (Google), ChatGPT (OpenAI), Grok (xAI) and Qwen (Alibaba) were used in December 2026, under the author's direction, for exploratory computation, derivations, code, Lean formalization, checks, literature search, figures and drafting.

# References {#sec.refs .unnumbered}

- **[AZ05]** J. Arazy, L. Zelenko, *Virtual eigenvalues of the high order Schrödinger operator II*, ESI Preprint **1706** (2005), https://www.esi.ac.at/preprints/esi1706.pdf.
- **[Bir61]** M. Š. Birman, *On the spectrum of singular boundary-value problems*, Mat. Sb. (N.S.) **55(97)** (1961), no. 2, 125-174.
- **[BGP07]** J. Brüning, V. Geyler, K. Pankrashkin, *On the number of bound states for weak perturbations of spin-orbit Hamiltonians*, J. Phys. A **40** (2007), no. 4, F113-F117, doi:10.1088/1751-8113/40/4/F01.
- **[CM06]** A. V. Chaplik, L. I. Magarill, *Bound states in a two-dimensional short-range potential induced by the spin-orbit interaction*, Phys. Rev. Lett. **96** (2006), 126402, doi:10.1103/PhysRevLett.96.126402, arXiv:cond-mat/0510271.
- **[Kla77]** M. Klaus, *On the bound state of Schrödinger operators in one dimension*, Ann. Physics **108** (1977), no. 2, 288-300, doi:10.1016/0003-4916(77)90015-X.
- **[RS78]** M. Reed, B. Simon, *Methods of Modern Mathematical Physics. IV. Analysis of Operators*, Academic Press, New York, 1978.
- **[Sch61]** J. Schwinger, *On the bound states of a given potential*, Proc. Natl. Acad. Sci. USA **47** (1961), no. 1, 122-129, doi:10.1073/pnas.47.1.122.
- **[Sim76]** B. Simon, *The bound state of weakly coupled Schrödinger operators in one and two dimensions*, Ann. Physics **97** (1976), no. 2, 279-288, doi:10.1016/0003-4916(76)90038-5.
