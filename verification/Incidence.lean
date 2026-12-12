import Core
/- Pairwise conflicts and full coverage for any implementation satisfying
   the slot selection conditions. Realizing these conditions with a polynomial
   list of equally sized parts is in PROOF.md. -/
namespace Core
open Label
variable {I J : Type}

inductive Token (I J : Type) where
  | pair (i : I)
  | column (z : J → Option I)
  | side (i : I) (s : Bool) (z : J → Option I)
open Token

def uses (f : Formula I J) : Token I J → Label I J → Prop
  | pair i, lit k _ => k = i
  | pair _, _ => False
  | column _, lit _ _ => False
  | column z, mark j => z j = none
  | column z, fill j l _ => z j = some l
  | side i s _, lit k t => k = i ∧ t = s
  | side i s z, mark j => f j i = some s ∧ z j = none
  | side i s z, fill j l t => (f j i = some s ∧ z j = some l) ∨
      (f j i = none ∧ l = i ∧ t = s)

def compatible (f : Formula I J) (j : J) (q : Option I) :=
  ∀ i, q = some i → f j i = none

structure Layout (f : Formula I J) (P : Token I J → Prop) : Prop where
  pairs : ∀ i, P (pair i)
  pure : ∃ z, P (column z)
  colsOK : ∀ z, P (column z) → valid f z
  sideOK : ∀ i s z, P (side i s z) → valid f z
  align : ∀ j k a b, compatible f j a → compatible f k b → (j = k → a = b) →
    ∃ z, P (column z) ∧ z j = a ∧ z k = b
  choose : ∀ i s j a, compatible f j a → ∃ z, P (side i s z) ∧ z j = a

variable {f : Formula I J} {P : Token I J → Prop} {u v : Label I J}
def share (f : Formula I J) (P : Token I J → Prop) (u v : Label I J) :=
  ∃ w, P w ∧ uses f w u ∧ uses f w v

theorem noExtra {w : Token I J} (x : uses f w u) (y : uses f w v) : clash f u v := by
  cases w <;> cases u <;> cases v <;> simp only [uses,clash] at * <;> grind

theorem shareSym (h : share f P u v) : share f P v u := by
  obtain ⟨w,a,b,c⟩ := h
  exact ⟨w,a,c,b⟩

theorem withMark (p : Layout f P) {j : J} {i : I} {s : Bool}
    (eq : f j i = some s) : share f P (lit i s) (mark j) := by
  obtain ⟨z,a,b⟩ := p.choose i s j none (by simp [compatible])
  exact ⟨_,a,⟨rfl,rfl⟩,⟨eq,b⟩⟩

theorem withFill (p : Layout f P) {j : J} {i l : I} {s t : Bool}
    (h : f j l = none) (eq : f j i = some s ∨ i = l ∧ s = t) :
    share f P (lit i s) (fill j l t) := by
  obtain ⟨z,a,b⟩ := p.choose i s j (some l) (by simp [compatible,h])
  refine ⟨_,a,⟨rfl,rfl⟩,?_⟩
  rcases eq with he | ⟨rfl,rfl⟩
  · exact Or.inl ⟨he,b⟩
  · exact Or.inr ⟨h,rfl,rfl⟩

theorem allConflicts (p : Layout f P) (a : allowed f u) (b : allowed f v) :
    share f P u v ↔ clash f u v := by
  constructor
  · rintro ⟨_,_,x,y⟩
    exact noExtra x y
  intro h
  cases u <;> cases v <;> simp only [clash,allowed] at *
  case lit.lit i s k t => exact ⟨_,p.pairs k,h,rfl⟩
  case lit.mark => exact withMark p h
  case mark.lit => exact shareSym (withMark p h)
  case lit.fill => exact withFill p b h
  case fill.lit => exact shareSym (withFill p a h)
  case mark.mark j k =>
    obtain ⟨z,d,e,g⟩ := p.align j k none none (by simp [compatible])
      (by simp [compatible]) (fun _ => rfl)
    exact ⟨_,d,e,g⟩
  case mark.fill j k l t =>
    obtain ⟨z,d,e,g⟩ := p.align j k none (some l) (by simp [compatible])
      (by simp [compatible,b]) (fun v => (h v).elim)
    exact ⟨_,d,e,g⟩
  case fill.mark j i s k =>
    obtain ⟨z,d,e,g⟩ := p.align j k (some i) none (by simp [compatible,a])
      (by simp [compatible]) (fun v => (h v.symm).elim)
    exact ⟨_,d,e,g⟩
  case fill.fill j i s k l t =>
    obtain ⟨z,d,e,g⟩ := p.align j k (some i) (some l) (by simp [compatible,a])
      (by simp [compatible,b]) (by grind)
    exact ⟨_,d,e,g⟩

def Full (f : Formula I J) (P : Token I J → Prop) (T : Chosen I J) :=
  ∀ w, P w → ∃ u, T u ∧ uses f w u

theorem fullFromCovers {T : Chosen I J} (p : Layout f P)
    (c : Covers f T) : Full f P T := by
  intro w hw
  cases w with
  | pair i =>
    obtain ⟨s,h⟩ := c.pairs i
    exact ⟨lit i s,h,rfl⟩
  | column z =>
    obtain ⟨j,h⟩ := c.columns z (p.colsOK z hw)
    cases eq : z j with
    | none =>
      rw [eq] at h
      exact ⟨mark j,h,eq⟩
    | some l =>
      rw [eq] at h
      obtain ⟨s,d⟩ := h
      exact ⟨fill j l s,d,eq⟩
  | side i s z =>
    rcases c.special i s z (p.sideOK i s z hw) with h|⟨j,r,h⟩|⟨j,r,h⟩
    · exact ⟨lit i s,h,⟨rfl,rfl⟩⟩
    · cases eq : z j with
      | none =>
        rw [eq] at h
        exact ⟨mark j,h,⟨r,eq⟩⟩
      | some l =>
        rw [eq] at h
        obtain ⟨t,d⟩ := h
        exact ⟨fill j l t,d,Or.inl ⟨r,eq⟩⟩
    · exact ⟨fill j i s,h,Or.inr ⟨r,rfl,rfl⟩⟩

-- An inclusion-maximal family of pairwise disjoint legal labels.
structure Packing (f : Formula I J) (P : Token I J → Prop) (T : Chosen I J) : Prop where
  legal : ∀ {u}, T u → allowed f u
  independent : ∀ {u v}, T u → T v → share f P u v → u = v
  maximal : ∀ u, allowed f u → ∃ v, T v ∧ share f P u v

theorem packEquiv (p : Layout f P) (T : Chosen I J) : Packing f P T ↔ Maximal f T := by
  constructor
  · intro h
    refine ⟨h.legal,fun a b c => h.independent a b ((allConflicts p (h.legal a) (h.legal b)).mpr c),?_⟩
    intro u hu
    obtain ⟨v,hv,hc⟩ := h.maximal u hu
    exact ⟨v,hv,(allConflicts p hu (h.legal hv)).mp hc⟩
  · intro h
    refine ⟨h.legal,fun a b c => h.independent a b ((allConflicts p (h.legal a) (h.legal b)).mp c),?_⟩
    intro u hu
    obtain ⟨v,hv,hc⟩ := h.dominates u hu
    exact ⟨v,hv,(allConflicts p hu (h.legal hv)).mpr hc⟩

theorem decision (p : Layout f P) :
    (∀ T, Packing f P T → Full f P T) ↔ ¬ SAT f := by
  constructor
  · rintro all ⟨x,hx⟩
    obtain ⟨z,hz⟩ := p.pure
    obtain ⟨u,hu,c⟩ := all _ ((packEquiv p _).mpr (satMaximal hx)) _ hz
    cases u <;> simp_all [assignment,uses]
  · intro no T h
    exact fullFromCovers p ((mainResult f).mpr no T ((packEquiv p T).mp h))

#print axioms decision
end Core
