import Std
/- Encoding the fibre and triangle transversals. No claim of formalizing
   Jackson's hardness theorem or the classification of maximal cliques. -/
namespace Robust
abbrev Colour := Fin 3
variable {V : Type}
abbrev Relation (V : Type) := V → V → Prop
abbrev Pick (V : Type) := V → Colour → Prop

def Proper (E : Relation V) (c : V → Colour) := ∀ u v, E u v → c u ≠ c v

def Hits (E : Relation V) (S : Pick V) : Prop :=
  (∀ v, ∃ a, S v a) ∧
  (∀ v a b, S v a → S v b → a = b) ∧
  (∀ u v a, E u v → S u a → ¬ S v a) ∧
  (∀ u v w a, E u v → E u w → E v w → S u a ∨ S v a ∨ S w a)

def Compatible (E : Relation V) (u v : V) (a b : Colour) :=
  u ≠ v ∧ (E u v → a ≠ b)

def ExtendsPairs (E : Relation V) :=
  ∀ u v a b, Compatible E u v a b → ∃ c, Proper E c ∧ c u = a ∧ c v = b

def CoversPairs (E : Relation V) :=
  ∀ u v a b, Compatible E u v a b → ∃ S, Hits E S ∧ S u a ∧ S v b

theorem three (a b c d : Fin 3) (h : a ≠ b) (i : a ≠ c) (j : b ≠ c) :
    a = d ∨ b = d ∨ c = d := by
  revert a b c d
  decide

theorem encode {E : Relation V} {c : V → Colour} (h : Proper E c) :
    Hits E (fun u a => c u = a) := by
  refine ⟨fun v => ⟨c v,rfl⟩,fun _ _ _ h1 h2 => h1.symm.trans h2,?_,?_⟩
  · intro u v a e ha hb
    exact h u v e (ha.trans hb.symm)
  · intro u v w a e f g
    have x := h u v e
    have y := h u w f
    have z := h v w g
    change c u = a ∨ c v = a ∨ c w = a
    exact three _ _ _ a x y z

theorem decode {E : Relation V} {S : Pick V} (h : Hits E S) :
    ∃ c, Proper E c ∧ ∀ v a, S v a → c v = a := by
  let c := fun v => Classical.choose (h.1 v)
  have picked : ∀ v, S v (c v) := fun v => Classical.choose_spec (h.1 v)
  refine ⟨c,?_,fun v a ha => h.2.1 v _ a (picked v) ha⟩
  intro u v e eq
  exact h.2.2.1 u v (c u) e (picked u) (eq.symm ▸ picked v)

theorem colourDecision (E : Relation V) : CoversPairs E ↔ ExtendsPairs E := by
  constructor
  · intro h u v a b valid
    obtain ⟨S,hs,hu,hv⟩ := h u v a b valid
    obtain ⟨c,hc,pick⟩ := decode hs
    exact ⟨c,hc,pick u a hu,pick v b hv⟩
  · intro h u v a b valid
    obtain ⟨c,hc,hu,hv⟩ := h u v a b valid
    exact ⟨_,encode hc,hu,hv⟩

#print axioms colourDecision
end Robust
