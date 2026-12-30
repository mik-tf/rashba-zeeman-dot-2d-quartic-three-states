import Mathlib

/-!
# Core Analytic Lemmas for the 2D Radial Rashba-Zeeman Quantum Dot

This module formalizes:
1. Rational dispersion bounds and spin-projector weight identity at quartic criticality (`α_R^2 = 2D`).
2. Rationalized quartic dispersion identity `p^2 + D - sqrt(D^2 + 2Dp^2) = p^4 / (p^2 + D + sqrt(D^2 + 2Dp^2))`.
3. Uniform orthogonal-complement Birman-Schwinger compression bound in complex inner product spaces.
4. Strict spin-channel logarithmic splitting (`L_+ > L_-`) and exact logarithmic derivative identity.
5. Exact algebraic square identity for the supercritical Mexican-hat ring dispersion.
-/

namespace RashbaDot

theorem quartic_dispersion_bounds (D p : ℝ) (hD : 0 < D) :
    let s := Real.sqrt (D ^ 2 + 2 * D * p ^ 2)
    let h := p ^ 4 / (p ^ 2 + D + s)
    p ^ 4 / (2 * D + 2 * p ^ 2) ≤ h ∧ h ≤ p ^ 4 / (2 * D) ∧
    (1 - D / s) / 2 = D * p ^ 2 / (s * (s + D)) := by
  intro s h
  have harg_pos : 0 < D ^ 2 + 2 * D * p ^ 2 := by positivity
  have hs_pos : 0 < s := Real.sqrt_pos.mpr harg_pos
  have hs_sq : s ^ 2 = D ^ 2 + 2 * D * p ^ 2 := Real.sq_sqrt harg_pos.le
  have hs_ge_D : D ≤ s := by
    have hD_sq : D ^ 2 ≤ s ^ 2 := by
      rw [hs_sq]
      linarith [mul_nonneg (by positivity : 0 ≤ 2 * D) (sq_nonneg p)]
    nlinarith [Real.sqrt_nonneg (D ^ 2 + 2 * D * p ^ 2)]
  have hs_le_Dp2 : s ≤ D + p ^ 2 := by
    have hsq : s ^ 2 ≤ (D + p ^ 2) ^ 2 := by
      rw [hs_sq]
      nlinarith [sq_nonneg (p ^ 2)]
    have h_nonneg : 0 ≤ D + p ^ 2 := by positivity
    nlinarith [Real.sqrt_nonneg (D ^ 2 + 2 * D * p ^ 2)]
  have hden_pos1 : 0 < 2 * D := by positivity
  have hden_pos2 : 0 < p ^ 2 + D + s := by positivity
  have hden_pos3 : 0 < 2 * D + 2 * p ^ 2 := by positivity
  have hp4_nn : 0 ≤ p ^ 4 := by positivity
  refine ⟨?_, ?_, ?_⟩
  · dsimp [h]
    exact div_le_div_of_nonneg_left hp4_nn hden_pos2 (by linarith)
  · dsimp [h]
    exact div_le_div_of_nonneg_left hp4_nn hden_pos1 (by linarith)
  · have hs_ne : s ≠ 0 := hs_pos.ne'
    have hsd_ne : s + D ≠ 0 := by linarith
    field_simp [hs_ne, hsd_ne]
    nlinarith [hs_sq]

theorem quartic_dispersion_identity (D p : ℝ) (hD : 0 < D) :
    let s := Real.sqrt (D ^ 2 + 2 * D * p ^ 2)
    p ^ 2 + D - s = p ^ 4 / (p ^ 2 + D + s) := by
  intro s
  have harg_pos : 0 < D ^ 2 + 2 * D * p ^ 2 := by positivity
  have hs_pos : 0 < s := Real.sqrt_pos.mpr harg_pos
  have hs_sq : s ^ 2 = D ^ 2 + 2 * D * p ^ 2 := Real.sq_sqrt harg_pos.le
  have hden : p ^ 2 + D + s ≠ 0 := by positivity
  rw [eq_div_iff hden]
  nlinarith [hs_sq]

theorem uniform_compression {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    (F G R x : E) (a : ℂ) (C b p eps h : ℝ)
    (hp : 0 ≤ p) (hb : 0 < b) (heps : 0 < eps) (hh : b * p ^ 4 ≤ h)
    (hF : F = a • G + R) (hxG : inner ℂ x G = 0) (hR : ‖R‖ ≤ C * p ^ 2) :
    p * ‖inner ℂ x F‖ ^ 2 / (eps + h) ≤ C ^ 2 * p * ‖x‖ ^ 2 / b := by
  rcases eq_or_lt_of_le hp with rfl | hp_pos
  · simp
  · have h_inner : inner ℂ x F = inner ℂ x R := by
      rw [hF, inner_add_right, inner_smul_right, hxG, mul_zero, zero_add]
    have h_cs : ‖inner ℂ x R‖ ≤ ‖x‖ * ‖R‖ := norm_inner_le_norm x R
    have h_cs2 : ‖inner ℂ x F‖ ≤ ‖x‖ * (C * p ^ 2) := by
      rw [h_inner]
      exact h_cs.trans (mul_le_mul_of_nonneg_left hR (norm_nonneg x))
    have h_sq : ‖inner ℂ x F‖ ^ 2 ≤ (‖x‖ * (C * p ^ 2)) ^ 2 := by
      have h1 : 0 ≤ ‖inner ℂ x F‖ := norm_nonneg _
      have h2 : 0 ≤ ‖x‖ * (C * p ^ 2) := h1.trans h_cs2
      nlinarith
    have hp4_pos : 0 < p ^ 4 := pow_pos hp_pos 4
    have hden_lb : b * p ^ 4 < eps + h := by linarith
    have hden_pos : 0 < b * p ^ 4 := mul_pos hb hp4_pos
    have hnum_nn : 0 ≤ p * ‖inner ℂ x F‖ ^ 2 := by positivity
    have hstep1 : p * ‖inner ℂ x F‖ ^ 2 / (eps + h) ≤ p * ‖inner ℂ x F‖ ^ 2 / (b * p ^ 4) := by
      exact div_le_div_of_nonneg_left hnum_nn hden_pos hden_lb.le
    have hstep2 : p * ‖inner ℂ x F‖ ^ 2 / (b * p ^ 4) ≤ p * (‖x‖ * (C * p ^ 2)) ^ 2 / (b * p ^ 4) := by
      refine div_le_div_of_nonneg_right ?_ hden_pos.le
      exact mul_le_mul_of_nonneg_left h_sq hp
    have h_eq : p * (‖x‖ * (C * p ^ 2)) ^ 2 / (b * p ^ 4) = C ^ 2 * p * ‖x‖ ^ 2 / b := by
      have hp_ne : p ≠ 0 := hp_pos.ne'
      have hb_ne : b ≠ 0 := hb.ne'
      field_simp [hp_ne, hb_ne]
    exact hstep1.trans (hstep2.trans_eq h_eq)

theorem log_channel_split (M0 M2 D c eps p : ℝ)
    (hM0 : 0 < M0) (hM2 : 0 < M2) (hD : 0 < D) (hc : 0 < c) (heps : 0 < eps) :
    M2 / 4 < M2 / 4 + M0 / (2 * D) ∧
    HasDerivAt (fun x => Real.log (eps + c * x ^ 4) / (4 * c)) (p ^ 3 / (eps + c * p ^ 4)) p := by
  have _ := hM2
  refine ⟨?_, ?_⟩
  · have hpos : 0 < M0 / (2 * D) := by positivity
    linarith
  · have hpoly : HasDerivAt (fun x : ℝ => eps + c * x ^ 4) (c * (4 * p ^ 3)) p := by
      have hp4 : HasDerivAt (fun x : ℝ => x ^ 4) (4 * p ^ 3) p := by
        simpa using (hasDerivAt_pow 4 p)
      exact (hp4.const_mul c).const_add eps
    have harg_pos : 0 < eps + c * p ^ 4 := by positivity
    have hlog : HasDerivAt (fun x : ℝ => Real.log (eps + c * x ^ 4)) (c * (4 * p ^ 3) / (eps + c * p ^ 4)) p :=
      hpoly.log harg_pos.ne'
    have hdiv := hlog.div_const (4 * c)
    convert hdiv using 1
    have hc_ne : c ≠ 0 := hc.ne'
    field_simp [hc_ne]

theorem ring_dispersion_identity (D α p : ℝ) (hα : α ≠ 0) :
    let s := Real.sqrt (D ^ 2 + α ^ 2 * p ^ 2)
    p ^ 2 - s - (-(α ^ 2 / 4) - D ^ 2 / α ^ 2) = (s - α ^ 2 / 2) ^ 2 / α ^ 2 := by
  intro s
  have hs_nn : 0 ≤ D ^ 2 + α ^ 2 * p ^ 2 := by positivity
  have hs_sq : s ^ 2 = D ^ 2 + α ^ 2 * p ^ 2 := Real.sq_sqrt hs_nn
  field_simp [hα]
  nlinarith [hs_sq]

end RashbaDot
