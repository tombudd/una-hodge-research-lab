/-
  UNA Hodge Research Lab — Hassett Cubic 4-Fold Lattice Sublemmas (Lean 4)
  Authorship Provenance: EXTERNALLY_ASSISTED_RESEARCH_PROTOTYPE_NOT_NATIVE_UNA
  Scope: Universal algebraic proofs (zero sorryAx) of Hassett (2000) rank-2
         H^{2,2}(X, Z) Gram determinants and congruences for special cubic 4-folds.
-/

namespace UnaHodgeHassett

/-- Universal det of M = [[3, 0], [0, 2*k]] is 6*k (d == 0 mod 6). -/
theorem hassett_det_mod6_zero (k : Int) :
    3 * (2 * k) - 0 * 0 = 6 * k := by
  omega

/-- Universal det of M = [[3, 1], [1, 2*k + 1]] is 6*k + 2 (d == 2 mod 6). -/
theorem hassett_det_mod6_two (k : Int) :
    3 * (2 * k + 1) - 1 * 1 = 6 * k + 2 := by
  omega

/-- Exact Gram determinant for C_8 (cubic 4-fold containing a plane): [[3, 1], [1, 3]] -> 8. -/
theorem hassett_c8_gram_det : (3 : Int) * 3 - 1 * 1 = 8 := by decide

/-- Exact Gram determinant for C_14 (Pfaffian cubic 4-fold): [[3, 1], [1, 5]] -> 14. -/
theorem hassett_c14_gram_det : (3 : Int) * 5 - 1 * 1 = 14 := by decide

#print axioms hassett_det_mod6_zero
#print axioms hassett_det_mod6_two
#print axioms hassett_c8_gram_det
#print axioms hassett_c14_gram_det

end UnaHodgeHassett
