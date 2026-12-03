import Mathlib

/-!
Public subset of independently compiled ADAMU proofs.
The declarations below reproduce Record 031 shiftedSquare and Record 036's
three posterior theorems from verification run 26 (source commit
7707f269992a353c2dc5c85105b21d82b664db17). This file makes no claim
to verify the decision-tree implementation or the continuous interval proof.
-/

namespace ADAMU.Record031

theorem shiftedSquare (n b c : ℤ) :
    8*(2*n^2+b*n+c) = (4*n+b)^2 + (8*c-b^2) := by
  ring

#print axioms shiftedSquare
end ADAMU.Record031

namespace ADAMU.Record036

/-- Acquisition relations apply to the same augmented source state. -/
def posterior {X Y : Type*} (S : Set X) (R : X → Y → Prop) (y : Y) : Set X :=
  {x | x ∈ S ∧ R x y}

/-- Sequential acquisition never reinitializes the shared state. -/
theorem sequentialPosterior {X Y Z : Type*} (S : Set X)
    (R : X → Y → Prop) (T : X → Z → Prop) (y : Y) (z : Z) :
    posterior (posterior S R y) T z = {x | x ∈ S ∧ R x y ∧ T x z} := by
  ext x
  simp only [posterior, Set.mem_setOf_eq, and_assoc]

/-- Diameter bounds persist when restricting the feasible set. -/
theorem posteriorDiameterMonotone {X : Type*} (S U : Set X) (g : X → ℝ) (D : ℝ)
    (hUS : U ⊆ S) (h : ∀ x ∈ S, ∀ z ∈ S, |g x-g z| ≤ D) :
    ∀ x ∈ U, ∀ z ∈ U, |g x-g z| ≤ D := by
  intro x hx z hz
  exact h x (hUS hx) z (hUS hz)

/-- Threshold semantics for an answer-dependent second query. -/
theorem adaptiveTwoStageDiameter {X Y Z : Type*} (S : Set X)
    (R : X → Y → Prop) (T : Y → X → Z → Prop) (g : X → ℝ) (D : ℝ) :
    (∀ y z, ∀ a ∈ posterior (posterior S R y) (T y) z,
      ∀ b ∈ posterior (posterior S R y) (T y) z, |g a-g b| ≤ D) ↔
    (∀ a ∈ S, ∀ b ∈ S, (∃ y z, R a y ∧ R b y ∧ T y a z ∧ T y b z) → |g a-g b| ≤ D) := by
  constructor
  · intro h a ha b hb hab
    rcases hab with ⟨y,z,hay,hby,haz,hbz⟩
    exact h y z a ⟨⟨ha,hay⟩,haz⟩ b ⟨⟨hb,hby⟩,hbz⟩
  · intro h y z a ha b hb
    change (a ∈ S ∧ R a y) ∧ T y a z at ha
    change (b ∈ S ∧ R b y) ∧ T y b z at hb
    exact h a ha.1.1 b hb.1.1 ⟨y,z,ha.1.2,hb.1.2,ha.2,hb.2⟩

#print axioms sequentialPosterior
#print axioms posteriorDiameterMonotone
#print axioms adaptiveTwoStageDiameter
end ADAMU.Record036
