namespace PNPFormal

/-- A literal is a variable or its negation. Variables are natural numbers. -/
inductive Lit where
  | pos : Nat → Lit
  | neg : Nat → Lit
  deriving DecidableEq, Repr

def evalLit (assign : Nat → Bool) : Lit → Bool
  | .pos index => assign index
  | .neg index => !(assign index)

def evalClause (assign : Nat → Bool) (clause : List Lit) : Bool :=
  clause.any (evalLit assign)

def evalCNF (assign : Nat → Bool) (clauses : List (List Lit)) : Bool :=
  clauses.all (evalClause assign)

/-- The empty clause has no true literal under any assignment. -/
theorem empty_clause_unsat (assign : Nat → Bool) : evalClause assign [] = false := by
  simp [evalClause]

/-- The two unit clauses `(x)` and `(¬x)` cannot be true together. -/
theorem contradictory_units_unsat (assign : Nat → Bool) (index : Nat) :
    evalCNF assign [[.pos index], [.neg index]] = false := by
  cases h : assign index <;> simp [evalCNF, evalClause, evalLit, h]

end PNPFormal
