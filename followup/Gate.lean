import Std
/- The marked prescription with the global controls on, and the last
   transcript step. This file assumes the stated graph-to-equation bridge.
   It does not assume that testing the predicates below is efficient. -/
namespace Gate
variable {V T X : Type}

-- t indexes a triangle, v an original vertex in a copy.
def Once (row : V → Prop) (s : V → Prop) : Prop :=
  ∃ v, row v ∧ s v ∧ ∀ w, row w → s w → w = v

def Colour (row : T → V → Prop) : Prop :=
  ∃ s, ∀ t, Once (row t) s

-- With the global controls on, only the alternative for x can survive.
-- d marks that alternative. z is its private vertex.
def CopyOK (row : T → V → Prop) (x : Prop) : Prop :=
  ∃ (s : V → Prop) (d z : T → Prop), ∀ t,
    ((Once (row t) s ∧ ¬d t) ∨ ((∀ v, row t v → ¬s v) ∧ d t)) ∧
    ((x ∧ ¬d t ∧ ¬z t) ∨ (¬x ∧ d t ∧ ¬z t) ∨ (¬x ∧ ¬d t ∧ z t))

theorem copyDecision (row : T → V → Prop) (x : Prop) :
    CopyOK row x ↔ (Colour row ∨ ¬x) := by
  constructor
  · rintro ⟨s,d,z,h⟩
    by_cases hx : x
    · left
      refine ⟨s, fun t => ?_⟩
      obtain ⟨one, link⟩ := h t
      rcases one with a | b
      · exact a.1
      · rcases link with p | p | p
        · exact absurd b.2 p.2.1
        · exact absurd hx p.1
        · exact absurd hx p.1
    · exact Or.inr hx
  · rintro (⟨s,hs⟩ | off)
    · refine ⟨s,fun _ => False, fun _ => ¬x,fun t =>
        ⟨Or.inl ⟨hs t,id⟩, ?_⟩⟩
      by_cases hx : x
      · exact Or.inl ⟨hx,id,fun no => no hx⟩
      · exact Or.inr (Or.inr ⟨hx,id,hx⟩)
    · exact ⟨fun _ => False,fun _ => True,fun _ => False,fun _ =>
        ⟨Or.inr ⟨fun _ _ => id,trivial⟩,Or.inr (Or.inl ⟨off,trivial,id⟩)⟩⟩

-- 'valid p' means some base partition selects exactly the plain labels p.
theorem marked (row : T → V → Prop) (valid : (X → Prop) → Prop)
    (existsBase : ∃ p, valid p) (sat : Prop)
    (rowOnly : (∃ p, valid p ∧ ∀ x, ¬p x) ↔ ¬sat) :
    (∃ p, valid p ∧ ∀ x, CopyOK row (p x)) ↔ (Colour row ∨ ¬sat) := by
  constructor
  · rintro ⟨p,hp,ok⟩
    by_cases hc : Colour row
    · exact Or.inl hc
    · exact Or.inr (rowOnly.mp ⟨p,hp,fun x =>
        ((copyDecision row (p x)).mp (ok x)).resolve_left hc⟩)
  · rintro (hc | hn)
    · obtain ⟨p,hp⟩ := existsBase
      exact ⟨p,hp,fun x => (copyDecision row (p x)).mpr (Or.inl hc)⟩
    · obtain ⟨p,hp,hx⟩ := rowOnly.mpr hn
      exact ⟨p,hp,fun x => (copyDecision row (p x)).mpr (Or.inr (hx x))⟩

-- At most two blocked positions leave an alternative free.
theorem room (i j : Fin 3) : ∃ k : Fin 3, k ≠ i ∧ k ≠ j := by
  revert i j
  decide

-- The true simulation is the unique path with no wrong answers.
theorem transcripts {Path : Type} (actual : Path)
    (accept wrongNo yesAll : Path → Prop)
    (correct : ∀ p, (¬ wrongNo p ∧ yesAll p) ↔ p = actual) :
    (∀ p, ¬ accept p → wrongNo p ∨ ¬ yesAll p) ↔ accept actual := by
  constructor
  · intro all
    apply Classical.byContradiction
    intro reject
    obtain ⟨hno,hyes⟩ := (correct actual).mpr rfl
    exact (all actual reject).elim hno (fun fail => fail hyes)
  · intro yes p reject
    by_cases no : wrongNo p
    · exact Or.inl no
    · exact Or.inr fun hy => reject (((correct p).mp ⟨no,hy⟩).symm ▸ yes)

#print axioms marked
#print axioms room
#print axioms transcripts
end Gate
