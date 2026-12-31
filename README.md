# Three-State Weak-Coupling Count and Spin-Channel Logarithmic Splitting at Quartic Criticality, and Supercritical Ring Comparison, in the 2D Radial Rashba-Zeeman Quantum Dot

Michaël Perreault, ORCID [0009-0003-0017-7658](https://orcid.org/0009-0003-0017-7658), Independent researcher.

Version 1.0.1, 2026-12-31. (DOI: [10.5281/zenodo.25822290](https://doi.org/10.5281/zenodo.25822290))

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25822290.svg)](https://doi.org/10.5281/zenodo.25822290)

For a two-dimensional radial Rashba-Zeeman quantum dot at quartic criticality ($\alpha_R^2 = 2D$, $D > 0$), the research paper establishes an exact three-way angular-momentum trichotomy, explicit spin-channel logarithmic splitting, an exact weak-coupling bound-state count of three below $-D$, and a comparison with the supercritical Mexican-hat ring regime ($\alpha_R^2 > 2D$).

## Main results

- **Three-way angular-momentum trichotomy (`Theorem 1.1`).** Across total angular momentum channels $j = m + 1/2$ ($n = j + 1/2 \in \mathbb{Z}$) for any nonzero bounded nonnegative radial potential $U \ge 0$ with $\int_0^\infty (1+r^6) U(r) r\,dr < \infty$ ($M_l = \int_0^\infty r^{l+1} U(r)\,dr$):
  - $n = 0$ ($j = -1/2$) collapses algebraically with $\varepsilon / v^2 \to \pi^2 M_0^2 / (16c)$, where $c = 1/(2D)$.
  - $n = \pm 1$ ($j = +1/2$ and $j = -3/2$) bind exponentially with $v \ln(1/\varepsilon_n) \to 4c / L_n$, where $L_- = M_2/4$ and $L_+ = M_2/4 + M_0/(2D) > L_-$, so $j = +1/2$ binds exponentially more strongly than $j = -3/2$.
  - $|n| \ge 2$ satisfies a uniform $O(1)$ threshold norm bound yielding strictly positive critical couplings $v_c(j) > 0$.
- **Exact three-state weak-coupling count (`Theorem 1.2`).** Orthogonal-complement compression in the three critical channels $n \in \{-1, 0, +1\}$ together with the uniform $|n| \ge 2$ threshold bound proves that for all sufficiently small $v > 0$, $H(v)$ has exactly three bound states below $-D$ (counting multiplicity: one each in $j = -1/2, +1/2, -3/2$).
- **Supercritical Mexican-hat ring comparison (`Theorem 1.3`).** For $\alpha_R^2 > 2D$ and $\int_0^\infty (1+r^2) U(r) r\,dr < \infty$, the lower dispersion attains its minimum on the circle $p_0 = \sqrt{\alpha_R^2/4 - D^2/\alpha_R^2} > 0$, and every angular channel $j \in \mathbb{Z} + 1/2$ collapses algebraically as $\varepsilon_j(v) \sim c_j v^2$.

Higher coupling thresholds ($v_2, v_3$) and subcritical regimes ($\alpha_R^2 < 2D$) lie outside the scope of the research paper.

## Contents

| Path | What it is |
|:--|:--|
| `paper.md`, `rashba-zeeman-dot-2d-quartic-three-states.pdf` | the research paper |
| `intro/intro.md`, `intro/intro.pdf` | a plain-language introduction |
| `lean/` | Lean 4 project on Mathlib v4.36.0 (`lean/RashbaDot/Core.lean` + statement file `lean/Challenge.lean`) |
| `code/` | exact rational algebraic check (`verify_identities.py`), pure-NumPy/mpmath illustration (`verify_rashba_dot.py`), and figure scripts |
| `figures/` | the three figures, as PDF and PNG |
| `results/` | numerical logs, boundary scan, Lean build log, and checksums |
| `PROVENANCE.md` | provenance, unformalized-prose inventory, and priority audit |

## Verification

```
pip install -r code/requirements.txt
make verify-sums # verify checksums before regenerating files
make -B check    # forced rerun of exact algebraic and pure-NumPy/mpmath illustration checks
make figures     # redraws the figures
make pdf         # needs pandoc and xelatex (via mdtexpdf)
make lean        # needs elan and lean-challenge-check; builds RashbaDot and verifies Challenge.lean
```

In Lean 4, `lean/RashbaDot/Core.lean` compiles with zero `sorry` and standard axioms only, formalizing the quartic dispersion bounds, spin-projector weight identity, conditional pointwise inner-product compression bound, logarithmic splitting identity, and first supercritical ring square identity, matched against the five statement-only `sorry` placeholders in `lean/Challenge.lean` via `lean-challenge-check`. Integration, Courant-Fischer min-max, Bessel remainder bounds, and the Hilbert-space Birman-Schwinger arguments are proved analytically in the research paper, with numerical illustrations in `code/verify_rashba_dot.py`.

## Cite as

Michaël Perreault, *Three-State Weak-Coupling Count and Spin-Channel Logarithmic Splitting at Quartic Criticality, and Supercritical Ring Comparison, in the 2D Radial Rashba-Zeeman Quantum Dot*, research paper, version 1.0.1, 2026. See `CITATION.cff`.

## Licenses

The text and figures are licensed under CC BY 4.0 (`LICENSE-paper.md`). The code and the Lean project are licensed under the MIT License (`LICENSE`).
