import Std
/- Core of the reduction. cf. Tao, Yang & Zang (arXiv:2608.11289), (5)-(12).
   Variables and clauses are arbitrary types. f j i is the sign satisfying
   variable i in clause j, or none if i is absent. Inclusion of the diagonal
   in clash lets domination include membership. -/
namespace Core
variable {I J : Type}
abbrev Formula (I J : Type) := J → I → Option Bool
def SAT (f : Formula I J) := ∃ x : I → Bool, ∀ j, ∃ i, f j i = some (x i)
inductive Label (I J : Type) where
  | lit (i : I) (s : Bool)
  | mark (j : J)
  | fill (j : J) (i : I) (s : Bool)
open Label
abbrev Chosen (I J : Type) := Label I J → Prop
def allowed (f : Formula I J) : Chosen I J
  | fill j i _ => f j i = none
  | _ => True

def clash (f : Formula I J) : Label I J → Label I J → Prop
  | lit i _, lit l _ => i = l
  | lit i s, mark j | mark j, lit i s => f j i = some s
  | lit i s, fill j l t | fill j l t, lit i s => f j i = some s ∨ (i = l ∧ s = t)
  | mark _, mark _ => True
  | mark j, fill k _ _ | fill k _ _, mark j => j ≠ k
  | fill j i _, fill k l _ => j ≠ k ∨ i = l

structure Maximal (f : Formula I J) (T : Chosen I J) : Prop where
  legal : ∀ {u}, T u → allowed f u
  independent : ∀ {u v}, T u → T v → clash f u v → u = v
  dominates : ∀ u, allowed f u → ∃ v, T v ∧ clash f u v

-- A clause slot is the marker or the pair for an absent variable.
def slot (j : J) (q : Option I) (T : Chosen I J) : Prop :=
  match q with
  | none => T (mark j)
  | some i => ∃ s, T (fill j i s)

def valid (f : Formula I J) (z : J → Option I) :=
  ∀ j i, z j = some i → f j i = none

-- These are the literal pairs, whole-slot columns, and signed special blocks.
-- Quantifying over all legal choices z includes every block used in the proof.
structure Covers (f : Formula I J) (T : Chosen I J) : Prop where
  pairs : ∀ i, ∃ s, T (lit i s)
  columns : ∀ z, valid f z → ∃ j, slot j (z j) T
  special : ∀ i s z, valid f z → T (lit i s) ∨
    (∃ j, f j i = some s ∧ slot j (z j) T) ∨
    (∃ j, f j i = none ∧ T (fill j i s))

variable {f : Formula I J} {T : Chosen I J}
def layer (T : Chosen I J) (j : J) := T (mark j) ∨ ∃ i s, T (fill j i s)

theorem oneLayer (h : Maximal f T) {j k} (hj : layer T j) (hk : layer T k) : j = k := by
  apply Classical.byContradiction
  intro ne
  rcases hj with u | ⟨i,s,u⟩ <;> rcases hk with v | ⟨l,t,v⟩
  · have e := h.independent u v (by trivial)
    cases e; exact ne rfl
  · cases h.independent u v ne
  · cases h.independent v u (Ne.symm ne)
  · have e := h.independent u v (Or.inl ne)
    cases e; exact ne rfl

theorem avoids (h : Maximal f T) {j} (hj : layer T j) {i s}
    (u : T (lit i s)) : f j i ≠ some s := by
  intro he
  rcases hj with v | ⟨l,t,v⟩
  · cases h.independent u v he
  · cases h.independent u v (Or.inl he)

theorem markForced (h : Maximal f T) {j} (hj : layer T j) : T (mark j) := by
  obtain ⟨v,hv,hc⟩ := h.dominates (mark j) trivial
  cases v with
  | lit i s => exact (avoids h hj hv hc).elim
  | mark k => rwa [oneLayer h hj (Or.inl hv)]
  | fill k i s => exact (hc (oneLayer h hj (.inr ⟨i,s,hv⟩))).elim

theorem literals (h : Maximal f T) (i : I) : ∃ s, T (lit i s) := by
  by_cases someLit : ∃ s, T (lit i s)
  · exact someLit
  have forced : ∀ s, ∃ j, layer T j ∧ (f j i = some s ∨ T (fill j i s)) := by
    intro s
    obtain ⟨v,hv,hc⟩ := h.dominates (lit i s) trivial
    cases v with
    | lit k t =>
      change i = k at hc
      subst k
      exact (someLit ⟨t,hv⟩).elim
    | mark j => exact ⟨j, Or.inl hv, Or.inl hc⟩
    | fill j k t =>
      refine ⟨j,.inr ⟨k,t,hv⟩,?_⟩
      change f j i = some s ∨ i = k ∧ s = t at hc
      rcases hc with he | ⟨rfl,rfl⟩
      · exact .inl he
      · exact .inr hv
  obtain ⟨j,hj,u⟩ := forced true
  obtain ⟨k,hk,v⟩ := forced false
  have eq := oneLayer h hj hk
  subst k
  rcases u with u|u <;> rcases v with v|v
  · simp [u] at v
  · have a : f j i = none := h.legal v
    simp [a] at u
  · have a : f j i = none := h.legal u
    simp [a] at v
  · cases h.independent u v (Or.inr rfl)

theorem fillForced (h : Maximal f T) {j} (hj : layer T j) {i}
    (absent : f j i = none) {s} (miss : ¬ T (lit i s)) : T (fill j i s) := by
  obtain ⟨v,hv,hc⟩ := h.dominates (fill j i s) absent
  cases v with
  | lit k t =>
    change f j k = some t ∨ k = i ∧ t = s at hc
    rcases hc with hc | ⟨rfl,rfl⟩
    · exact (avoids h hj hv hc).elim
    · contradiction
  | mark k => exact (hc (oneLayer h (Or.inl hv) hj)).elim
  | fill k l t =>
    have eq := oneLayer h hj (.inr ⟨l,t,hv⟩)
    subst k
    have il : i = l := Or.resolve_left hc (fun ne => ne rfl)
    subst l
    by_cases e : s = t
    · rwa [e]
    obtain ⟨r,hr⟩ := literals h i
    have rt : r ≠ t := by
      intro er
      cases h.independent hr hv (Or.inr ⟨rfl,er⟩)
    have rs : r = s := by cases r <;> cases s <;> cases t <;> simp_all
    exact (miss (rs ▸ hr)).elim

theorem layerCovers (h : Maximal f T) {j} (hj : layer T j) : Covers f T := by
  have hit : ∀ z, valid f z → slot j (z j) T := by
    intro z hz
    cases e : z j with
    | none => exact markForced h hj
    | some i =>
      obtain ⟨s,hs⟩ := literals h i
      refine ⟨!s,fillForced h hj (hz _ _ e) ?_⟩
      intro he
      have eq := h.independent hs he rfl
      cases s <;> cases eq
  refine ⟨literals h,fun z hz => ⟨j,hit z hz⟩,?_⟩
  intro i s z hz
  by_cases t : T (lit i s)
  · exact .inl t
  right
  cases e : f j i with
  | none => exact .inr ⟨j,e,fillForced h hj e t⟩
  | some r =>
    obtain ⟨p,hp⟩ := literals h i
    have pr : p ≠ r := by
      intro eq
      exact avoids h hj hp (by rw [eq,e])
    have ps : p ≠ s := by
      intro eq
      exact t (eq ▸ hp)
    have eq : r = s := by cases r <;> cases s <;> cases p <;> simp_all
    exact .inl ⟨j,by rw [eq] at e; exact e,hit z hz⟩

theorem noLayerSAT (h : Maximal f T) (no : ∀ j, ¬layer T j) : SAT f := by
  let x := fun i => Classical.choose (literals h i)
  refine ⟨x,?_⟩
  intro j
  obtain ⟨v,hv,hc⟩ := h.dominates (mark j) trivial
  cases v with
  | lit i s =>
    have chosen : T (lit i (x i)) := Classical.choose_spec (literals h i)
    have eq := h.independent hv chosen rfl
    cases eq
    exact ⟨i,hc⟩
  | mark k => exact (no k (.inl hv)).elim
  | fill k i s => exact (no k (.inr ⟨i,s,hv⟩)).elim

def assignment (x : I → Bool) : Chosen I J
  | lit i s => x i = s
  | _ => False

theorem satMaximal {x : I → Bool} (hx : ∀ j, ∃ i, f j i = some (x i)) :
    Maximal f (assignment x) := by
  constructor
  · intro u hu
    cases u <;> simp_all [assignment,allowed]
  · intro u v hu hv hc
    cases u <;> cases v <;> simp_all [assignment,clash]
  · intro u _
    cases u with
    | lit i s => exact ⟨lit i (x i),rfl,rfl⟩
    | mark j =>
      obtain ⟨i,hi⟩ := hx j
      exact ⟨lit i (x i),rfl,hi⟩
    | fill j l s =>
      obtain ⟨i,hi⟩ := hx j
      exact ⟨lit i (x i),rfl,Or.inl hi⟩

theorem mainResult (f : Formula I J) :
    (∀ T, Maximal f T → Covers f T) ↔ ¬ SAT f := by
  constructor
  · rintro all ⟨x,hx⟩
    have hit := (all _ (satMaximal hx)).columns (fun _ => none) (by simp [valid])
    obtain ⟨_,bad⟩ := hit
    exact bad
  · intro unsat S h
    by_cases existsLayer : ∃ j, layer S j
    · obtain ⟨j,hj⟩ := existsLayer
      exact layerCovers h hj
    · exact (unsat (noLayerSAT h (fun j e => existsLayer ⟨j,e⟩))).elim
#print axioms mainResult
end Core
