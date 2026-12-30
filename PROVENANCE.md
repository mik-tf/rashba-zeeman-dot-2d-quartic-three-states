# Provenance

Author model family: Gemini (Google)
Referee model family: ChatGPT (OpenAI)
Priority auditor model family: ChatGPT (OpenAI)

Paper: "Three-State Weak-Coupling Count and Spin-Channel Logarithmic Splitting at Quartic Criticality, and Supercritical Ring Comparison, in the 2D Radial Rashba-Zeeman Quantum Dot", author Michaël Perreault. Dates are UTC.

## Commit log

| Date (UTC) | Commit | Milestone |
|---|---|---|
| 2026-12-30 | `497861d1` | Pure-NumPy/mpmath verification suite, Lean 4 formalization (`lean/RashbaDot/Core.lean` and `lean/Challenge.lean`), publication figures, manuscript (`paper.md`), companion introduction (`intro/intro.md`), literature/news/Zulip/bibliography checks, and boundary-hypothesis scan. |
| 2026-12-30 | `c9f1d207` | Round 1 fixes addressing independent `ChatGPT (OpenAI)` mathematical refereeing and `Qwen (Alibaba)` structural review at `497861d1`. |
| 2026-12-30 | `e7995273` | Round 2 fixes addressing `ChatGPT (OpenAI)` and `Qwen (Alibaba)` R2 reviews at `c9f1d207`; reviewed in Round 3 by `ChatGPT (OpenAI)`. |
| 2026-12-30 | `e4063ccd` | Round 3 fixes addressing `ChatGPT (OpenAI)` R3 review at `e7995273`; reviewed in Round 4 by `ChatGPT (OpenAI)`. |
| 2026-12-30 | `730c60fb` | Round 4 fixes addressing `ChatGPT (OpenAI)` R4 review at `e4063ccd` (dated priority audit record and `[BGP07]` correction); reviewed in Round 5 by `ChatGPT (OpenAI)`. |
| 2026-12-30 | `25587cda` | Round 5 fixes addressing `ChatGPT (OpenAI)` R5 review at `730c60fb`; reviewed in Round 6 by `ChatGPT (OpenAI)`. |
| 2026-12-30 | `0bfb4fbf` | Round 6 fixes addressing `ChatGPT (OpenAI)` R6 review at `25587cda`; reviewed in Round 7 by `ChatGPT (OpenAI)` and `Qwen (Alibaba)` (`MT-45` `ACCEPT`). |
| 2026-12-30 | `763b2047` | Round 7 fixes addressing `ChatGPT (OpenAI)` R7 review at `0bfb4fbf`; reviewed in Round 8 by `ChatGPT (OpenAI)` and `Qwen (Alibaba)` (`MT-45` `ACCEPT`). |
| 2026-12-30 | `4c65358b` | Round 8 wording fix in priority audit addressing `ChatGPT (OpenAI)` R8 review at `763b2047`; Round 9 `ACCEPT` + `CONVERGING: yes` from both `ChatGPT (OpenAI)` and `Qwen (Alibaba)` (`4c65358b`). |
| 2026-12-30 | `3c0463a1` | Added statement/audio-description comments, Figure 2/3 bridging prose, and rational algebraic verification (`code/verify_identities.py`, `results/verify_identities.txt`); reviewed in Round 10 by `ChatGPT (OpenAI)`. |
| 2026-12-30 | `da2f89d2` | Round 10 qualifiers for Figure 2/3 scope and statement-certificate attribution; reviewed in Round 11 by `ChatGPT (OpenAI)`. |
| 2026-12-30 | `2e526d4e` | Round 11 Figure 2 caption, Figure 3 lower-endpoint, and `code/verify_identities.py` exact-vs-sampled split; reviewed in Round 12 by `ChatGPT (OpenAI)`. |
| 2026-12-30 | `8f0d16c4` | Round 12 half-open three-channel interval qualifier at $\varepsilon = 10^{-8}$; Round 13 `ACCEPT` + `CONVERGING: yes` from `ChatGPT (OpenAI)`. |
| 2026-12-30 | `44afbce2` | Explicit proof anchors on Lemmas 3.1, 3.2, and 3.3 and pre-release `public_repo: null`; Round 14 `ACCEPT` + `CONVERGING: yes` from both `ChatGPT (OpenAI)` and `Qwen (Alibaba)`. |
| 2026-12-30 | `f3154714` | Explicit `Proof of Lemma \ref{lem.evals}` anchor; Round 15 `ACCEPT` + `CONVERGING: yes` from both `ChatGPT (OpenAI)` and `Qwen (Alibaba)`. |

## Authorship

- Idea and mathematical direction: Michaël Perreault, ORCID 0009-0003-0017-7658 (Independent researcher).
- AI assistance: disclosed in the `Use of AI` section using canonical product-family names (`Gemini (Google)`, `ChatGPT (OpenAI)`, `Grok (xAI)`, and `Qwen (Alibaba)`). None of them is a named author.
- Prior work by others is cited in the paper.

## Unformalized-Prose Lemma Inventory

| Lemma / Result | Status (new or cited) | Why not in Lean/C99 | Checked by independent referee family |
|---|---|---|---|
| Kato-Rellich self-adjointness of $H_0$ and Birman-Schwinger equivalence | cited (`[RS78]`, `[Bir61]`, `[Sch61]`) | Standard unbounded operator / spectral theory outside Mathlib | ChatGPT (OpenAI) (`497861d1` through `f3154714`) |
| Lemma 2.1 (Hilbert-Schmidt compactness of $K(E)$ and $\sigma_{\mathrm{ess}}$) | new | Plancherel + Young convolution estimate on $L^2(\mathbb{R}^2)$ outside Mathlib | ChatGPT (OpenAI) (`497861d1` through `f3154714`) |
| Partial-wave Hankel unitary reduction to $A_0(p)$ and $P_-(p)$ | new | Bessel Jacobi-Anger identity and Hankel unitary transform on $L^2((0,\infty), r\,dr)$ | ChatGPT (OpenAI) (`497861d1` through `f3154714`) |
| Lemma 3.1 (Uniform Bessel remainder bounds $\|J_m(x)\|\le x$, $\|J_n(x)\|\le x^2/2$) | new | Contour/integral representation of $J_n$ outside Mathlib | ChatGPT (OpenAI) (`497861d1` through `f3154714`) |
| Lemma 3.2 (Uniform $\|K_{n-1}(\varepsilon)\| \le M_{\mathrm{unif}}$ for $\|n\|\ge 2$ and $v_c(j)<\infty$) | new | Uniform momentum-split Hilbert-space operator norm bound | ChatGPT (OpenAI) (`497861d1` through `f3154714`) |
| Lemma 3.3 (Taylor remainders in $n\in\{-1,0,+1\}$ and Courant-Fischer min-max step) | new (uses cited min-max) | Bessel Taylor expansion and min-max eigenvalue bound for compact operators | ChatGPT (OpenAI) (`497861d1` through `f3154714`) |
| Lemma 4.1 (Leading small-$\varepsilon$ asymptotics for $\mu_1(K_{n-1}(\varepsilon))$ in $n\in\{-1,0,+1\}$) | new | Asymptotic evaluation of radial momentum integrals with $O(\ln(1/\varepsilon))$ / $O(1)$ remainder | ChatGPT (OpenAI) (`497861d1` through `f3154714`) |
| Lemma 5.1(2), the second equality, equality set, and Taylor expansion of Lemma 5.1(1), and Theorem 1.3 | new | Real-analytic zero-set measure argument for $J_{m+1}(p_0 r)$, ring dispersion Taylor bound, and ring resonance integral | ChatGPT (OpenAI) (`497861d1` through `f3154714`) |
| Theorems 1.1 and 1.2 (Critical trichotomy and exact three-state weak-coupling count) | new | Assembly combining Lemma 3.2, Lemma 3.3, and Lemma 4.1 across $\bigoplus_{n\in\mathbb{Z}} K_{n-1}(\varepsilon)$ | ChatGPT (OpenAI) (`497861d1` through `f3154714`) |

Note: The five core algebraic, inner-product compression, and differential identities (`RashbaDot.quartic_dispersion_identity`, `RashbaDot.quartic_dispersion_bounds`, `RashbaDot.uniform_compression`, `RashbaDot.log_channel_split`, and `RashbaDot.ring_dispersion_identity`, including only the first square equality of Lemma 5.1(1) and the pointwise conditional compression bound) are formally proved in Lean 4 (`lean/RashbaDot/Core.lean`) with zero `sorry` and standard axioms only, and matched against the statement-only `sorry` file `lean/Challenge.lean`.

## Cross-Family Adversarial Priority Audit

- Auditor model family: ChatGPT (OpenAI)
- Audit record: Dated, attributed priority audit completed by `ChatGPT (OpenAI)` (`2026-12-30`), cross-checked against the dated prior-art, news, and static Lean Zulip search records kept in the research repository outside the public release file list.
- Closest adjacent works audited at full-text / theorem & intermediate-estimate level: `[CM06]` (`PRL 96 (2006) 126402`, `arXiv:cond-mat/0510271`), `[BGP07]` (`J. Phys. A 40 (2007) F113-F117`, `arXiv:math-ph/0611080`, Theorem 1 Fourier matrix / max-min minimum-set criterion), and `[AZ05]` (`ESI Preprint 1706`, Theorems 4.2 and 4.3).
- Background scalar weak-coupling references compared by bibliographic record and known $-\Delta$ scope (no Rashba spin-orbit term): `[Sim76]` (`Ann. Physics 97 (1976) 279-288`) and `[Kla77]` (`Ann. Physics 108 (1977) 288-300`).
- Scope note: Inspected theorem statements, proof bodies, and concrete intermediate estimates of the three closest adjacent works (`[CM06]` pole approximation on $p_0 = |\alpha_R|/2$ after `(9)`; `[BGP07]` Theorem 1 Fourier matrix and trial-state limits `(9)`-`(10)` where the shifted free matrix tends to zero and the potential matrix tends to $(2\pi/e)\widehat{V}(p_m - p_n)$; `[AZ05]` characteristic-branch bounds `(4.13)`-`(4.14)` within the `(4.12)` error transferring the logarithmic asymptotic to `(4.31)`, with equal logarithmic coefficients in the radial scalar case of Example 4.1), not merely titles or abstracts. Verified that `[CM06]` addresses zero Zeeman splitting ($D = 0$, infinite ring ladder), `[BGP07]` gives a general Fourier matrix criterion on minimum sets (displayed with equal diagonals) without analyzing $\alpha_R^2 = 2D$ quartic criticality, uniform $|n|\ge 2$ threshold bounds, or the spin-projector split $L_+ > L_-$, and `[AZ05]` analyzes scalar fourth-order operators without spinor structure.
- Verdict: CLEAR (provisional on unsearched indexes and `[Sim76]`/`[Kla77]` full texts).
