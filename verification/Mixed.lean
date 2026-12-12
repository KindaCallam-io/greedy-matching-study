import Std
/- Mixed-size component. A choice (i,false) is the private singleton.
   A choice (i,true) also takes all ground elements of set i.
   Maximal matchings project bijectively onto the set indices. -/
namespace Mixed
variable {I X : Type}
abbrev Family (I X : Type) := I → X → Prop
abbrev Sel (I : Type) := I → Bool → Prop
def uses (a : Family I X) (i : I) (s : Bool) : Sum I X → Prop
  | .inl j => j = i
  | .inr x => s = true ∧ a i x

def Matching (a : Family I X) (T : Sel I) :=
  ∀ i s j t v, T i s → T j t → uses a i s v → uses a j t v → i = j ∧ s = t

def Maximal (a : Family I X) (T : Sel I) :=
  Matching a T ∧ ∀ i s, ∃ j t v, T j t ∧ uses a i s v ∧ uses a j t v

def Perfect (a : Family I X) (T : Sel I) :=
  Matching a T ∧ ∀ v, ∃ i s, T i s ∧ uses a i s v

def Exact (a : Family I X) :=
  ∃ P : I → Prop, ∀ x, ∃ i, P i ∧ a i x ∧ ∀ j, P j → a j x → j = i

theorem onePerIndex {a : Family I X} {T : Sel I} (h : Maximal a T) (i : I) :
    ∃ s, T i s ∧ ∀ t, T i t → t = s := by
  obtain ⟨j,t,v,hj,l,r⟩ := h.2 i false
  cases v with
  | inr x => cases l.1
  | inl k =>
    change k = i at l
    change k = j at r
    subst k
    subst j
    exact ⟨t,hj,fun u hu => (h.1 i u i t (.inl i) hu hj rfl rfl).2⟩

theorem cover (a : Family I X) : (∃ T, Perfect a T) ↔ Exact a := by
  constructor
  · rintro ⟨T,h,all⟩
    refine ⟨fun i => T i true,fun x => ?_⟩
    obtain ⟨i,s,hi,hs⟩ := all (.inr x)
    change s = true ∧ a i x at hs
    obtain ⟨rfl,hx⟩ := hs
    exact ⟨i,hi,hx,fun j hj hy =>
      (h j true i true (.inr x) hj hi ⟨rfl,hy⟩ ⟨rfl,hx⟩).1⟩
  · rintro ⟨P,h⟩
    refine ⟨fun i s => (s = true ↔ P i), ?_, ?_⟩
    · intro i s j t v hi hj l r
      cases v with
      | inl k =>
        change k = i at l
        change k = j at r
        subst k
        subst j
        cases s <;> cases t <;> simp_all
      | inr x =>
        obtain ⟨k,_,_,unique⟩ := h x
        exact ⟨(unique i (hi.mp l.1) l.2).trans (unique j (hj.mp r.1) r.2).symm,
               l.1.trans r.1.symm⟩
    · intro v
      cases v with
      | inl i =>
        by_cases hp : P i
        · exact ⟨i,true,by simp [hp],rfl⟩
        · exact ⟨i,false,by simp [hp],rfl⟩
      | inr x =>
        obtain ⟨i,hp,hx,_⟩ := h x
        exact ⟨i,true,by simp [hp],rfl,hx⟩

-- Once maximal matchings of disjoint components are paired, adding the
-- constant private count preserves and reflects equality of sizes.
def EqualSizes {A : Type} (s : A → Nat) := ∀ u v, s u = s v

theorem productSizes {A B : Type} (l : A → Nat) (r : B → Nat) (a : A)
    (eq : EqualSizes l) :
    EqualSizes (fun p : A × B => l p.1 + r p.2) ↔ EqualSizes r := by
  constructor
  · intro h u v
    exact Nat.add_left_cancel (h (a,u) (a,v))
  · intro h u v
    change l u.1 + r u.2 = l v.1 + r v.2
    rw [eq u.1 v.1,h u.2 v.2]

#print axioms onePerIndex
#print axioms cover
#print axioms productSizes
end Mixed
