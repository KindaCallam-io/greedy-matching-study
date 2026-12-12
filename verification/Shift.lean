import Strong
/- Discharge the abstract Layout hypotheses using indexed slots and cyclic
   shifts. Column c of a shifted row selects slot c+d. The paper sends a
   slot a to a+d, so our d enumerates the inverse shifts. This only reorders
   parts. The leftover columns in the variable parts need only be valid. -/
namespace Core
open Token
variable {I J : Type} {b : Nat} {f : Formula I J}

structure Rows (f : Formula I J) (b : Nat) where
  positive : 0 < b
  row : J
  atSlot : J → Fin b → Option I
  legal : ∀ j a, compatible f j (atSlot j a)
  onto : ∀ j q, compatible f j q → ∃ a, atSlot j a = q

-- Negative control from the independent review. Fixing an ignored
-- coordinate to the marker in all side tokens invalidates Layout.choose.
theorem fixed_marker_fails {P : Token I J → Prop} {j : J} {i : I} (absent : f j i = none)
    (fixed : ∀ z, P (side i true z) → z j = none) : ¬ Layout f P := by
  intro h
  obtain ⟨z,hz,e⟩ := h.choose i true j (some i) (by simp [compatible,absent])
  have bad := fixed z hz
  simp [e] at bad

#print axioms fixed_marker_fails

namespace Rows
variable (r : Rows f b)

theorem translate (u v : Fin b) : ∃ d : Fin b, u + d = v := by
  have pos : 0 < b := Nat.lt_of_le_of_lt (Nat.zero_le _) u.isLt
  refine ⟨⟨(b-u.val+v.val) % b, Nat.mod_lt _ pos⟩, Fin.ext ?_⟩
  rw [Fin.val_add]
  change (u.val + (b-u.val+v.val) % b) % b = v.val
  rw [Nat.add_mod_mod, ← Nat.add_assoc, Nat.add_sub_of_le (Nat.le_of_lt u.isLt),
      Nat.add_mod_left, Nat.mod_eq_of_lt v.isLt]

noncomputable def shifted (h : J) (c d : Fin b) (j : J) :=
  open Classical in r.atSlot j (if j = h then c+d else c)

def sameIndex (a : Fin b) (j : J) := r.atSlot j a

def present (extra : (J → Option I) → Prop) : Token I J → Prop
  | pair _ => True
  | column z => (∃ h c d, z = r.shifted h c d) ∨ extra z
  | side _ _ z => ∃ t, z = r.sameIndex t

theorem build (extra : (J → Option I) → Prop)
    (ok : ∀ z, extra z → valid f z) : Layout f (r.present extra) := by
  let zero : Fin b := ⟨0,r.positive⟩
  constructor
  · intro _; trivial
  · exact ⟨_, Or.inl ⟨r.row,zero,zero,rfl⟩⟩
  · intro z hz
    rcases hz with ⟨h,c,d,rfl⟩|other
    · intro j; exact r.legal j _
    · exact ok z other
  · rintro i s z ⟨a,rfl⟩ j
    exact r.legal j a
  · intro j k a q ha hq he
    obtain ⟨u,hu⟩ := r.onto j a ha
    obtain ⟨v,hv⟩ := r.onto k q hq
    obtain ⟨d,hd⟩ := translate v u
    refine ⟨r.shifted j v d, Or.inl ⟨j,v,d,rfl⟩,?_,?_⟩
    · simp [shifted,hd,hu]
    · by_cases eq : j = k
      · subst k; simp [shifted,hd,hu,he rfl]
      · simp [shifted,Ne.symm eq,hv]
  · intro i s j q hq
    obtain ⟨a,ha⟩ := r.onto j q hq
    exact ⟨r.sameIndex a,⟨a,rfl⟩,ha⟩

#print axioms build
end Rows
end Core
