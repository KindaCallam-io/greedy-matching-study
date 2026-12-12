import Incidence
namespace Core
open Label
variable {I J : Type} {f : Formula I J} {P : Token I J → Prop}

-- Every ordinary edge of the conflict graph lies in a strong clique.
def GeneralPartition (f : Formula I J) :=
  ∀ u v, allowed f u → allowed f v → u ≠ v → clash f u v →
    ∃ C : Chosen I J, C u ∧ C v ∧ (∀ a, C a → allowed f a) ∧
      (∀ a b, C a → C b → clash f a b) ∧
      (∀ T, Maximal f T → ∃ a, T a ∧ C a)

theorem graphDecision (p : Layout f P) {j k : J} (ne : j ≠ k)
    (separate : ∀ i s, f j i = some s → f k i ≠ some s) :
    GeneralPartition f ↔ ¬ SAT f := by
  constructor
  · rintro all ⟨x,hx⟩
    obtain ⟨C,a,b,_,clique,strong⟩ :=
      all (mark j) (mark k) trivial trivial (by simpa using ne) trivial
    obtain ⟨v,hv,mem⟩ := strong _ (satMaximal hx)
    cases v with
    | lit i s => exact separate i s (clique _ _ mem a) (clique _ _ mem b)
    | mark j => exact hv
    | fill j i s => exact hv
  · intro no u v hu hv _ adjacency
    obtain ⟨w,hw,x,y⟩ := (allConflicts p hu hv).mpr adjacency
    refine ⟨fun a => allowed f a ∧ uses f w a, ⟨hu,x⟩, ⟨hv,y⟩,fun _ a => a.1,
      fun _ _ a b => noExtra a.2 b.2,?_⟩
    intro T h
    obtain ⟨a,ha,c⟩ := (decision p).mpr no _ ((packEquiv p T).mpr h) w hw
    exact ⟨a,ha,h.legal ha,c⟩

#print axioms graphDecision
end Core
