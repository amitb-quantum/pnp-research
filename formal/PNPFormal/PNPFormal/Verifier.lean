namespace PNPFormal

/-- A Boolean variable index. Indices are zero-based natural numbers. -/
abbrev VarIndex := Nat

/-- A literal is a variable index together with a polarity.
    `negated = false` means the positive literal. -/
structure Literal where
  index : VarIndex
  negated : Bool
  deriving DecidableEq, Repr

abbrev Clause := List Literal

/-- A CNF formula declares how many variables it uses and lists its clauses.
    A declaration does not by itself guarantee that every index lies in range. -/
structure CNF where
  numVars : Nat
  clauses : List Clause
  deriving DecidableEq, Repr

def literalInRange (numVars : Nat) (lit : Literal) : Bool :=
  decide (lit.index < numVars)

def clauseInRange (numVars : Nat) (clause : Clause) : Bool :=
  clause.all (literalInRange numVars)

def formulaInRange (formula : CNF) : Bool :=
  formula.clauses.all (clauseInRange formula.numVars)

def assignmentSized (numVars : Nat) (assign : List Bool) : Bool :=
  decide (assign.length = numVars)

/-- Sequential lookup. An index past the end is `none`, not a default value.
    This is the memory access charged by the cost model: it walks the list. -/
def lookup : List Bool → Nat → Option Bool
  | [], _ => none
  | bit :: _, 0 => some bit
  | _ :: rest, n + 1 => lookup rest n

/-- Read one assignment bit. A missing index is `none`, not a default value. -/
def evalLiteral (assign : List Bool) (lit : Literal) : Option Bool :=
  match lookup assign lit.index with
  | none => none
  | some bit => some (bit != lit.negated)

def clauseSatisfied (assign : List Bool) (clause : Clause) : Bool :=
  clause.any fun lit =>
    match evalLiteral assign lit with
    | some true => true
    | _ => false

def formulaSatisfied (assign : List Bool) (formula : CNF) : Bool :=
  formula.clauses.all (clauseSatisfied assign)

/-- Accept a candidate exactly when three checks succeed:
    the assignment has one bit per declared variable, every literal index
    lies strictly below that declaration, and every clause contains a true literal.

    An empty clause fails the third check. An empty clause list passes it.
    A short or long assignment fails the first check. An index equal to
    `numVars` fails the second check. -/
def verify (formula : CNF) (assign : List Bool) : Bool :=
  assignmentSized formula.numVars assign &&
    formulaInRange formula &&
    formulaSatisfied assign formula

theorem evalLiteral_eq_some_true (assign : List Bool) (lit : Literal) :
    evalLiteral assign lit = some true ↔ lookup assign lit.index = some (!lit.negated) := by
  cases h : lookup assign lit.index with
  | none => simp [evalLiteral, h]
  | some bit =>
      simp [evalLiteral, h]
      cases bit <;> cases lit.negated <;> simp

theorem clauseInRange_iff (numVars : Nat) (clause : Clause) :
    clauseInRange numVars clause = true ↔ ∀ lit ∈ clause, lit.index < numVars := by
  induction clause with
  | nil => simp [clauseInRange]
  | cons head tail ih =>
      simp [clauseInRange, List.all_cons, literalInRange, Bool.and_eq_true]

theorem clausesInRange_iff (numVars : Nat) (clauses : List Clause) :
    clauses.all (clauseInRange numVars) = true ↔
      ∀ clause ∈ clauses, ∀ lit ∈ clause, lit.index < numVars := by
  induction clauses with
  | nil => simp
  | cons head tail ih =>
      simp [List.all_cons, clauseInRange_iff, ih]

theorem clauseSatisfied_iff (assign : List Bool) (clause : Clause) :
    clauseSatisfied assign clause = true ↔
      ∃ lit ∈ clause, evalLiteral assign lit = some true := by
  induction clause with
  | nil => simp [clauseSatisfied]
  | cons head tail ih =>
      simp only [clauseSatisfied, List.any_cons, Bool.or_eq_true]
      constructor
      · intro h
        cases h with
        | inl hhead =>
            cases hmatch : evalLiteral assign head with
            | none => simp [hmatch] at hhead
            | some bit =>
                cases bit
                · simp [hmatch] at hhead
                · exact ⟨head, List.mem_cons_self, hmatch⟩
        | inr htail =>
            obtain ⟨lit, hmem, htrue⟩ := ih.mp htail
            exact ⟨lit, List.mem_cons_of_mem head hmem, htrue⟩
      · intro h
        obtain ⟨lit, hmem, htrue⟩ := h
        cases List.mem_cons.mp hmem with
        | inl heq =>
            subst heq
            left
            simp [htrue]
        | inr htail =>
            right
            exact ih.mpr ⟨lit, htail, htrue⟩

theorem clausesSatisfied_iff (assign : List Bool) (clauses : List Clause) :
    clauses.all (clauseSatisfied assign) = true ↔
      ∀ clause ∈ clauses, ∃ lit ∈ clause, evalLiteral assign lit = some true := by
  induction clauses with
  | nil => simp
  | cons head tail ih =>
      simp [List.all_cons, Bool.and_eq_true, clauseSatisfied_iff, ih]

theorem formulaInRange_iff (formula : CNF) :
    formulaInRange formula = true ↔
      ∀ clause ∈ formula.clauses, ∀ lit ∈ clause, lit.index < formula.numVars := by
  simpa [formulaInRange] using clausesInRange_iff formula.numVars formula.clauses

theorem formulaSatisfied_iff (assign : List Bool) (formula : CNF) :
    formulaSatisfied assign formula = true ↔
      ∀ clause ∈ formula.clauses, ∃ lit ∈ clause, evalLiteral assign lit = some true := by
  simpa [formulaSatisfied] using clausesSatisfied_iff assign formula.clauses

/-- The Boolean verifier accepts exactly the candidates that are total,
    in range, and satisfying. -/
theorem verify_iff_satisfies (formula : CNF) (assign : List Bool) :
    verify formula assign = true ↔
      assign.length = formula.numVars ∧
        (∀ clause ∈ formula.clauses, ∀ lit ∈ clause, lit.index < formula.numVars) ∧
        (∀ clause ∈ formula.clauses, ∃ lit ∈ clause,
          lookup assign lit.index = some (!lit.negated)) := by
  constructor
  · intro h
    unfold verify at h
    rw [Bool.and_eq_true, Bool.and_eq_true] at h
    obtain ⟨⟨hsize, hrange⟩, hsat⟩ := h
    refine ⟨?_, (formulaInRange_iff formula).mp hrange, ?_⟩
    · simpa [assignmentSized, decide_eq_true_iff] using hsize
    · intro clause hmem
      obtain ⟨lit, hlit, htrue⟩ :=
        ((formulaSatisfied_iff assign formula).mp hsat) clause hmem
      exact ⟨lit, hlit, (evalLiteral_eq_some_true assign lit).mp htrue⟩
  · intro h
    obtain ⟨hlen, hrange, hsat⟩ := h
    unfold verify
    rw [Bool.and_eq_true, Bool.and_eq_true]
    refine ⟨⟨?_, (formulaInRange_iff formula).mpr hrange⟩, ?_⟩
    · simpa [assignmentSized, decide_eq_true_iff] using hlen
    · apply (formulaSatisfied_iff assign formula).mpr
      intro clause hmem
      obtain ⟨lit, hlit, hbit⟩ := hsat clause hmem
      exact ⟨lit, hlit, (evalLiteral_eq_some_true assign lit).mpr hbit⟩

theorem verify_rejects_empty_clause (formula : CNF) (assign : List Bool)
    (clause : Clause) (hmem : clause ∈ formula.clauses) (hempty : clause = []) :
    verify formula assign = false := by
  cases hver : verify formula assign with
  | false => rfl
  | true =>
      obtain ⟨_, _, hsat⟩ := (verify_iff_satisfies formula assign).mp hver
      obtain ⟨lit, hlit, _⟩ := hsat clause hmem
      simp [hempty] at hlit

theorem verify_accepts_empty_formula (numVars : Nat) (assign : List Bool)
    (hlen : assign.length = numVars) :
    verify { numVars := numVars, clauses := [] } assign = true := by
  apply (verify_iff_satisfies _ _).mpr
  refine ⟨hlen, ?_, ?_⟩
  · intro clause hmem
    cases hmem
  · intro clause hmem
    cases hmem

theorem verify_rejects_wrong_length (formula : CNF) (assign : List Bool)
    (hlen : assign.length ≠ formula.numVars) :
    verify formula assign = false := by
  cases hver : verify formula assign with
  | false => rfl
  | true =>
      obtain ⟨heq, _, _⟩ := (verify_iff_satisfies formula assign).mp hver
      exact (hlen heq).elim

theorem verify_rejects_out_of_range (formula : CNF) (assign : List Bool)
    (clause : Clause) (lit : Literal)
    (hclause : clause ∈ formula.clauses) (hlit : lit ∈ clause)
    (hidx : formula.numVars ≤ lit.index) :
    verify formula assign = false := by
  cases hver : verify formula assign with
  | false => rfl
  | true =>
      obtain ⟨_, hrange, _⟩ := (verify_iff_satisfies formula assign).mp hver
      exact (Nat.not_lt_of_ge hidx (hrange clause hclause lit hlit)).elim

theorem empty_formula_example :
    verify { numVars := 0, clauses := [] } [] = true := by
  decide

theorem empty_clause_example :
    verify { numVars := 1, clauses := [[]] } [true] = false := by
  decide

theorem short_assignment_example :
    verify { numVars := 1, clauses := [] } [] = false := by
  decide

theorem index_boundary_example :
    verify { numVars := 1, clauses := [[{ index := 1, negated := false }]] } [true] = false := by
  decide

theorem unit_positive_example :
    verify { numVars := 1, clauses := [[{ index := 0, negated := false }]] } [true] = true := by
  decide

theorem unit_positive_wrong_bit_example :
    verify { numVars := 1, clauses := [[{ index := 0, negated := false }]] } [false] = false := by
  decide

end PNPFormal
