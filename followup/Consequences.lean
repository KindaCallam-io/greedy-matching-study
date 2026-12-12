import Strong
/- The triangle obstruction, with reflexive clash only for the endpoint
   cases. A disjoint stable set has no endpoint and so needs a genuine
   common neighbor. -/
namespace Core
open Label
variable {I J : Type} {f : Formula I J} {P : Token I J → Prop}

def Triangle (f : Formula I J) :=
  ∀ u v, allowed f u → allowed f v → u ≠ v → clash f u v →
  ∀ T, Maximal f T → ¬ T u → ¬ T v → ∃ a, T a ∧ clash f a u ∧ clash f a v

theorem triangleOfCover (h : GeneralPartition f) : Triangle f := by
  intro u v hu hv ne edge T maximal _ _
  obtain ⟨C,cu,cv,_,clique,strong⟩ := h u v hu hv ne edge
  obtain ⟨a,ha,ca⟩ := strong T maximal
  exact ⟨a,ha,clique a u ca cu,clique a v ca cv⟩

theorem triangleDecision (p : Layout f P) {j k : J} (ne : j ≠ k)
    (sep : ∀ i s, f j i = some s → f k i ≠ some s) :
    Triangle f ↔ ¬ SAT f := by
  constructor
  · rintro triangle ⟨x,hx⟩
    obtain ⟨a,ha,hj,hk⟩ := triangle (mark j) (mark k) trivial trivial
      (by simpa using ne) trivial _ (satMaximal hx) (by simp [assignment]) (by simp [assignment])
    cases a with
    | lit i s => exact sep i s hj hk
    | mark j => exact ha
    | fill j i s => exact ha
  · intro unsat
    exact triangleOfCover ((graphDecision p ne sep).mpr unsat)
#print axioms triangleDecision
end Core
