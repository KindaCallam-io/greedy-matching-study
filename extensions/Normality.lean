import Std

/- Independent formulation of the cover equivalence. No finiteness, maximal-cover or cycle lemma assumptions.
   On a finite input, an arbitrary family with the coverage property can be
   reduced to one representative through each vertex. -/
namespace CrossCover

def Normal {V : Type} (E : V → V → Prop) : Prop :=
  ∃ (K S : Type) (C : K → V → Prop) (A : S → V → Prop),
    (∀ v, ∃ k, C k v) ∧
    (∀ v, ∃ s, A s v) ∧
    (∀ k x y, C k x → C k y → x = y ∨ E x y) ∧
    (∀ s x y, A s x → A s y → ¬E x y) ∧
    (∀ k s, ∃ v, C k v ∧ A s v)

abbrev Col := Fin 3
def Three {I : Type} (X : I → I → Prop) : Prop :=
  ∃ f : I → Col, ∀ i j, X i j → f i ≠ f j

inductive Vertex (I : Type) where
  | r | q | p (i : I) | a (i : I) | b (i : I) | c (i : I) | t (i : I) (k : Col)
open Vertex
variable {I : Type} (X : I → I → Prop)

def E : Vertex I → Vertex I → Prop
  | r,q | q,r | r,p _ | p _,r | r,c _ | c _,r => True
  | p i,a j | a i,p j | a i,b j | b i,a j | b i,c j | c i,b j
  | p i,t j _ | t i _,p j => i = j
  | t i d,t j e => (i = j ∧ d ≠ e) ∨ (X i j ∧ d = e)
  | _,_ => False

theorem extract (h : Normal (E X)) : Three X := by
  obtain ⟨K,S,C,A,cc,ac,clique,stable,cross⟩ := h
  obtain ⟨R,sr⟩ := ac r
  have choice (i : I) : ∃ d, A R (t i d) := by
    obtain ⟨P,sp⟩ := ac (p i)
    obtain ⟨L,sa⟩ := ac (a i)
    obtain ⟨ka,ha⟩ := cc (a i)
    obtain ⟨kb,hb⟩ := cc (b i)
    obtain ⟨kc,hc⟩ := cc (c i)
    obtain ⟨kp,hp⟩ := cc (p i)
    have ca (v) (hv : C ka v) : v = p i ∨ v = a i ∨ v = b i := by
      have := clique ka _ _ ha hv
      cases v <;> simp [E] at this ⊢ <;> grind
    have cb (v) (hv : C kb v) : v = a i ∨ v = b i ∨ v = c i := by
      have := clique kb _ _ hb hv
      cases v <;> simp [E] at this ⊢ <;> grind
    have cd (v) (hv : C kc v) : v = b i ∨ v = c i ∨ v = r := by
      have := clique kc _ _ hc hv
      cases v <;> simp [E] at this ⊢ <;> grind
    have nrp : ¬A R (p i) := fun h' => stable R _ _ sr h' trivial
    have nrc : ¬A R (c i) := fun h' => stable R _ _ sr h' trivial
    have npa : ¬A P (a i) := fun h' => stable P _ _ sp h' rfl
    have npr : ¬A P r := fun h' => stable P _ _ sp h' trivial
    -- If the set through p misses b, the clique through b must contain c.
    -- The set through r must then use b. It forces b into the clique
    -- through a, leaving the set through p no admissible intersection.
    have pb : A P (b i) := by
      apply Classical.byContradiction
      intro miss
      have bc : C kb (c i) := by
        obtain ⟨v,hv,av⟩ := cross kb P
        rcases cb v hv with h'|h'|h' <;> subst v <;> first | assumption | contradiction
      have rb : A R (b i) := by
        obtain ⟨v,hv,av⟩ := cross kb R
        rcases cb v hv with h'|h'|h' <;> subst v
        · simpa [E] using clique kb _ _ hv bc
        · exact av
        · contradiction
      have ab : C ka (b i) := by
        obtain ⟨v,hv,av⟩ := cross ka R
        rcases ca v hv with h'|h'|h' <;> subst v
        · contradiction
        · exact False.elim (stable R _ _ av rb rfl)
        · exact hv
      obtain ⟨v,hv,av⟩ := cross ka P
      rcases ca v hv with h'|h'|h' <;> subst v
      · simpa [E] using clique ka _ _ hv ab
      · contradiction
      · contradiction
    have cb' : C kc (b i) := by
      obtain ⟨v,hv,av⟩ := cross kc P
      rcases cd v hv with h'|h'|h' <;> subst v
      · exact hv
      · exact False.elim (stable P _ _ pb av rfl)
      · contradiction
    have two (v) (hv : C kc v) : v = b i ∨ v = c i := by
      rcases cd v hv with h'|h'|h' <;> subst v
      · exact Or.inl rfl
      · exact Or.inr rfl
      · exact False.elim (by simpa [E] using clique kc _ _ cb' hv)
    have rb : A R (b i) := by
      obtain ⟨v,hv,av⟩ := cross kc R
      rcases two v hv with h'|h' <;> subst v
      · exact av
      · contradiction
    have lc : A L (c i) := by
      obtain ⟨v,hv,av⟩ := cross kc L
      rcases two v hv with h'|h' <;> subst v
      · exact False.elim (stable L _ _ sa av rfl)
      · exact av
    have nor : ¬C kp r := by
      intro kr
      obtain ⟨v,hv,av⟩ := cross kp L
      have u := clique kp _ _ hp hv
      have w := clique kp _ _ kr hv
      cases v <;> simp [E] at u w
      · exact stable L _ _ lc av trivial
      · subst_vars; exact stable L _ _ sa av rfl
    obtain ⟨v,hv,av⟩ := cross kp R
    have u := clique kp _ _ hp hv
    cases v <;> simp [E] at u
    · contradiction
    · subst_vars; contradiction
    · subst_vars; exact False.elim (stable R _ _ av rb rfl)
    · subst_vars; exact ⟨_,av⟩
  let f := fun i => Classical.choose (choice i)
  have sel (i) : A R (t i (f i)) := Classical.choose_spec (choice i)
  exact ⟨f,fun i j e eq => stable R _ _ (sel i) (sel j) (Or.inr ⟨e,eq⟩)⟩


inductive Block (I : Type) where
  | leaf | ab (i : I) | bc (i : I) | choices (i : I)

def inBlock : Block I → Vertex I → Prop
  | .leaf, v => v = r ∨ v = q
  | .ab i, v => v = a i ∨ v = b i
  | .bc i, v => v = b i ∨ v = c i
  | .choices i, v => v = p i ∨ ∃ d, v = t i d

inductive Row where
  | first | last | shift (d : Col)

def inRow (f : I → Col) : Row → Vertex I → Prop
  | .first, q | .first, p _ | .first, b _ => True
  | .last, q | .last, a _ | .last, c _ => True
  | .last, t i k => f i = k
  | .shift _, r | .shift _, b _ => True
  | .shift d, t i k => f i + d = k
  | _, _ => False

theorem construct (h : Three X) : Normal (E X) := by
  obtain ⟨f,proper⟩ := h
  refine ⟨Block I,Row,inBlock,inRow f,?_,?_,?_,?_,?_⟩
  · intro v
    cases v with
    | r => exact ⟨.leaf,Or.inl rfl⟩
    | q => exact ⟨.leaf,Or.inr rfl⟩
    | p i => exact ⟨.choices i,Or.inl rfl⟩
    | a i => exact ⟨.ab i,Or.inl rfl⟩
    | b i => exact ⟨.ab i,Or.inr rfl⟩
    | c i => exact ⟨.bc i,Or.inr rfl⟩
    | t i d => exact ⟨.choices i,Or.inr ⟨d,rfl⟩⟩
  · intro v
    cases v with
    | r => exact ⟨.shift 0,trivial⟩
    | q | p _ | b _ => exact ⟨.first,trivial⟩
    | a _ | c _ => exact ⟨.last,trivial⟩
    | t i d =>
      have all : ∀ x y : Col, ∃ k : Col, x + k = y := by decide
      obtain ⟨k,hk⟩ := all (f i) d
      exact ⟨.shift k,hk⟩
  · intro k x y hx hy
    cases k <;> simp only [inBlock] at hx hy
    · rcases hx with rfl|rfl <;> rcases hy with rfl|rfl <;> simp [E]
    · rcases hx with rfl|rfl <;> rcases hy with rfl|rfl <;> simp [E]
    · rcases hx with rfl|rfl <;> rcases hy with rfl|rfl <;> simp [E]
    · rcases hx with rfl|⟨d,rfl⟩ <;> rcases hy with rfl|⟨e,rfl⟩ <;> simp [E]
      by_cases he : d = e <;> simp [he]
  · intro s x y hx hy
    have cancel : ∀ x y d : Col, x+d=y+d → x=y := by decide
    cases s <;> cases x <;> cases y <;> simp [inRow,E] at hx hy ⊢
    all_goals grind
  · intro k s
    cases k with
    | leaf =>
      cases s with
      | first | last => exact ⟨q,Or.inr rfl,trivial⟩
      | shift _ => exact ⟨r,Or.inl rfl,trivial⟩
    | ab i =>
      cases s with
      | first | shift _ => exact ⟨b i,Or.inr rfl,trivial⟩
      | last => exact ⟨a i,Or.inl rfl,trivial⟩
    | bc i =>
      cases s with
      | first | shift _ => exact ⟨b i,Or.inl rfl,trivial⟩
      | last => exact ⟨c i,Or.inr rfl,trivial⟩
    | choices i =>
      cases s with
      | first => exact ⟨p i,Or.inl rfl,trivial⟩
      | last => exact ⟨t i (f i),Or.inr ⟨_,rfl⟩,rfl⟩
      | shift d => exact ⟨t i (f i + d),Or.inr ⟨_,rfl⟩,rfl⟩

theorem reduction : Normal (E X) ↔ Three X :=
  ⟨extract X,fun h => construct X h⟩

#print axioms reduction
end CrossCover
