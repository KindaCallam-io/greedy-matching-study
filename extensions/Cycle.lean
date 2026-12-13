import Std

/- pa ab bc cr rp record membership of the five maximal edges.
   The graph-theoretic derivation of the last three hypotheses is in NORMAL.md. -/
namespace NormalCover

theorem forced (pa ab bc cr rp : Prop)
    (coverA : pa ∨ ab) (coverB : ab ∨ bc) (coverC : bc ∨ cr)
    (throughR : pa → bc → False)
    (throughP : ab → cr → False)
    (throughA : bc → rp → False) :
    ¬pa ∧ ab ∧ bc ∧ ¬cr ∧ ¬rp := by
  have npa : ¬pa := by
    intro h
    exact throughP (coverB.resolve_right (throughR h)) (coverC.resolve_left (throughR h))
  have ab' := coverA.resolve_left npa
  have ncr := throughP ab'
  have bc' := coverC.resolve_right ncr
  exact ⟨npa, ab', bc', ncr, throughA bc'⟩

#print axioms forced
end NormalCover
