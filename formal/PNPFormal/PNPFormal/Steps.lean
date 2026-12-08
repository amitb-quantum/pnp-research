import PNPFormal.Cost

/-!
# A step-counted verifier

`Cost.lean` bounds `verifyWork`, a cost function written by hand. Nothing there
ties `verifyWork` to the computation `verify` performs. This file closes that gap.

Each function below with a `C` suffix mirrors one function of `Verifier.lean`
clause for clause: the same recursion, the same short-circuiting `&&` and `any`,
and the same early exit. It returns the original function's result together
with a count of the steps taken.

* `verifyC_result` proves that the first component is exactly `verify`.
* `verifyC_steps_le_verifyWork` proves the count is at most
  `verifyWork + clauses.length`. The extra term exists because the range pass and
  the satisfaction pass each charge one step per clause visited, while
  `verifyWork` charges one separator per clause.
* `verifyC_steps_quadratic` proves the count is at most `(inputBits + 2) ^ 2`.

## Charges

* `lookup` charges one step per call, including the final call that returns.
* Computing the assignment length charges one step per cell. Comparing it with
  the declared variable count charges the binary length of that count.
* A range test on a literal charges the binary lengths of its index and of the
  variable count.
* A polarity test charges one step.
* Each pass charges one step per clause it visits.

This is an instrumented evaluation in a stated cost model. It is not a
`TM2ComputableInPolyTime` theorem; claim C020 remains open.
-/

namespace PNPFormal

/-! ## Instrumented functions -/

/-- `lookup` together with the number of calls it makes. -/
def lookupC : List Bool → Nat → Option Bool × Nat
  | [], _ => (none, 1)
  | bit :: _, 0 => (some bit, 1)
  | _ :: rest, n + 1 =>
      let r := lookupC rest n
      (r.1, r.2 + 1)

/-- `assignmentSized`: walk the list to obtain its length, then compare. -/
def sizedC (numVars : Nat) (assign : List Bool) : Bool × Nat :=
  (assignmentSized numVars assign, assign.length + binDigits numVars)

/-- `literalInRange`: one comparison of the index with the declared count. -/
def literalInRangeC (numVars : Nat) (lit : Literal) : Bool × Nat :=
  (literalInRange numVars lit, binDigits lit.index + binDigits numVars)

/-- `clauseInRange`, which is `List.all` and stops at the first failure. -/
def clauseInRangeC (numVars : Nat) : Clause → Bool × Nat
  | [] => (true, 0)
  | lit :: rest =>
      let h := literalInRangeC numVars lit
      if h.1 then
        let t := clauseInRangeC numVars rest
        (t.1, h.2 + t.2)
      else (false, h.2)

/-- `formulaInRange` over the clause list. One step per clause visited. -/
def clausesInRangeC (numVars : Nat) : List Clause → Bool × Nat
  | [] => (true, 0)
  | clause :: rest =>
      let h := clauseInRangeC numVars clause
      if h.1 then
        let t := clausesInRangeC numVars rest
        (t.1, 1 + h.2 + t.2)
      else (false, 1 + h.2)

/-- `evalLiteral`: one lookup, then one polarity test. -/
def evalLiteralC (assign : List Bool) (lit : Literal) : Option Bool × Nat :=
  let r := lookupC assign lit.index
  ((match r.1 with
    | none => none
    | some bit => some (bit != lit.negated)), r.2 + 1)

/-- The test `clauseSatisfied` applies to each literal. -/
def isSomeTrue : Option Bool → Bool
  | some true => true
  | _ => false

/-- `clauseSatisfied`, which is `List.any` and stops at the first true literal. -/
def clauseSatisfiedC (assign : List Bool) : Clause → Bool × Nat
  | [] => (false, 0)
  | lit :: rest =>
      let e := evalLiteralC assign lit
      if isSomeTrue e.1 then (true, e.2)
      else
        let t := clauseSatisfiedC assign rest
        (t.1, e.2 + t.2)

/-- `formulaSatisfied` over the clause list. One step per clause visited. -/
def clausesSatisfiedC (assign : List Bool) : List Clause → Bool × Nat
  | [] => (true, 0)
  | clause :: rest =>
      let h := clauseSatisfiedC assign clause
      if h.1 then
        let t := clausesSatisfiedC assign rest
        (t.1, 1 + h.2 + t.2)
      else (false, 1 + h.2)

/-- `verify`, with the short-circuit of `&&`: a failed size check skips both
    passes, and a failed range check skips the satisfaction pass. -/
def verifyC (formula : CNF) (assign : List Bool) : Bool × Nat :=
  let s := sizedC formula.numVars assign
  if s.1 then
    let r := clausesInRangeC formula.numVars formula.clauses
    if r.1 then
      let t := clausesSatisfiedC assign formula.clauses
      (t.1, s.2 + r.2 + t.2)
    else (false, s.2 + r.2)
  else (false, s.2)

/-! ## The instrumented functions compute the originals -/

theorem lookupC_result (assign : List Bool) (index : Nat) :
    (lookupC assign index).1 = lookup assign index := by
  induction assign generalizing index with
  | nil => simp [lookupC, lookup]
  | cons bit rest ih =>
      cases index with
      | zero => simp [lookupC, lookup]
      | succ n => simp [lookupC, lookup, ih]

theorem evalLiteralC_result (assign : List Bool) (lit : Literal) :
    (evalLiteralC assign lit).1 = evalLiteral assign lit := by
  cases h : lookup assign lit.index <;> simp [evalLiteralC, evalLiteral, lookupC_result, h]

theorem clauseInRangeC_result (numVars : Nat) (clause : Clause) :
    (clauseInRangeC numVars clause).1 = clauseInRange numVars clause := by
  induction clause with
  | nil => simp [clauseInRangeC, clauseInRange]
  | cons lit rest ih =>
      cases h : literalInRange numVars lit <;>
        simp [clauseInRangeC, clauseInRange, literalInRangeC, h, ih]

theorem clausesInRangeC_result (numVars : Nat) (clauses : List Clause) :
    (clausesInRangeC numVars clauses).1 = clauses.all (clauseInRange numVars) := by
  induction clauses with
  | nil => simp [clausesInRangeC]
  | cons clause rest ih =>
      cases h : clauseInRange numVars clause <;>
        simp [clausesInRangeC, clauseInRangeC_result, h, ih]

theorem clauseSatisfied_cons (assign : List Bool) (lit : Literal) (rest : Clause) :
    clauseSatisfied assign (lit :: rest) =
      (isSomeTrue (evalLiteral assign lit) || clauseSatisfied assign rest) := by
  unfold clauseSatisfied
  rw [List.any_cons]
  cases h : evalLiteral assign lit with
  | none => simp [isSomeTrue]
  | some bit => cases bit <;> simp [isSomeTrue]

theorem clauseSatisfiedC_result (assign : List Bool) (clause : Clause) :
    (clauseSatisfiedC assign clause).1 = clauseSatisfied assign clause := by
  induction clause with
  | nil => simp [clauseSatisfiedC, clauseSatisfied]
  | cons lit rest ih =>
      rw [clauseSatisfied_cons, ← ih]
      simp only [clauseSatisfiedC, evalLiteralC_result]
      cases isSomeTrue (evalLiteral assign lit) <;> simp

theorem clausesSatisfiedC_result (assign : List Bool) (clauses : List Clause) :
    (clausesSatisfiedC assign clauses).1 = clauses.all (clauseSatisfied assign) := by
  induction clauses with
  | nil => simp [clausesSatisfiedC]
  | cons clause rest ih =>
      cases h : clauseSatisfied assign clause <;>
        simp [clausesSatisfiedC, clauseSatisfiedC_result, h, ih]

/-- The step-counted verifier returns exactly what `verify` returns. -/
theorem verifyC_result (formula : CNF) (assign : List Bool) :
    (verifyC formula assign).1 = verify formula assign := by
  have hr := clausesInRangeC_result formula.numVars formula.clauses
  have ht := clausesSatisfiedC_result assign formula.clauses
  unfold verifyC verify formulaInRange formulaSatisfied
  simp only [sizedC]
  cases hs : assignmentSized formula.numVars assign <;>
    cases hrng : formula.clauses.all (clauseInRange formula.numVars) <;>
    simp [hr, ht, hrng]

/-! ## Step bounds -/

/-- `lookup` makes at most one call per cell plus the call that returns. -/
theorem lookupC_steps (assign : List Bool) (index : Nat) :
    (lookupC assign index).2 ≤ assign.length + 1 := by
  induction assign generalizing index with
  | nil => simp [lookupC]
  | cons bit rest ih =>
      cases index with
      | zero => simp [lookupC]
      | succ n =>
          have := ih n
          simp only [lookupC, List.length_cons]
          omega

/-- Full-scan charge of the range pass on one clause. -/
def rangeWorkLits (headerBits : Nat) : Clause → Nat
  | [] => 0
  | lit :: rest => binDigits lit.index + headerBits + rangeWorkLits headerBits rest

/-- Full-scan charge of the satisfaction pass on one clause. -/
def satWorkLits (assignLen : Nat) : Clause → Nat
  | [] => 0
  | _ :: rest => assignLen + 2 + satWorkLits assignLen rest

theorem rangeWork_add_satWork (assignLen headerBits : Nat) (clause : Clause) :
    rangeWorkLits headerBits clause + satWorkLits assignLen clause =
      workLits assignLen headerBits clause := by
  induction clause with
  | nil => simp [rangeWorkLits, satWorkLits, workLits]
  | cons lit rest ih =>
      simp only [rangeWorkLits, satWorkLits, workLits]
      omega

theorem clauseInRangeC_steps (numVars : Nat) (clause : Clause) :
    (clauseInRangeC numVars clause).2 ≤ rangeWorkLits (binDigits numVars) clause := by
  induction clause with
  | nil => simp [clauseInRangeC, rangeWorkLits]
  | cons lit rest ih =>
      simp only [clauseInRangeC, literalInRangeC, rangeWorkLits]
      split <;> (try simp only) <;> omega

theorem evalLiteralC_steps (assign : List Bool) (lit : Literal) :
    (evalLiteralC assign lit).2 ≤ assign.length + 2 := by
  have hl := lookupC_steps assign lit.index
  have heq : (evalLiteralC assign lit).2 = (lookupC assign lit.index).2 + 1 := rfl
  omega

theorem clauseSatisfiedC_steps (assign : List Bool) (clause : Clause) :
    (clauseSatisfiedC assign clause).2 ≤ satWorkLits assign.length clause := by
  induction clause with
  | nil => simp [clauseSatisfiedC, satWorkLits]
  | cons lit rest ih =>
      have he := evalLiteralC_steps assign lit
      simp only [clauseSatisfiedC, satWorkLits]
      split <;> (try simp only) <;> omega

/-- Full-scan charge of the range pass, one step per clause included. -/
def rangeWorkClauses (headerBits : Nat) : List Clause → Nat
  | [] => 0
  | clause :: rest => 1 + rangeWorkLits headerBits clause + rangeWorkClauses headerBits rest

/-- Full-scan charge of the satisfaction pass, one step per clause included. -/
def satWorkClauses (assignLen : Nat) : List Clause → Nat
  | [] => 0
  | clause :: rest => 1 + satWorkLits assignLen clause + satWorkClauses assignLen rest

theorem clausesInRangeC_steps (numVars : Nat) (clauses : List Clause) :
    (clausesInRangeC numVars clauses).2 ≤ rangeWorkClauses (binDigits numVars) clauses := by
  induction clauses with
  | nil => simp [clausesInRangeC, rangeWorkClauses]
  | cons clause rest ih =>
      have hc := clauseInRangeC_steps numVars clause
      simp only [clausesInRangeC, rangeWorkClauses]
      split <;> (try simp only) <;> omega

theorem clausesSatisfiedC_steps (assign : List Bool) (clauses : List Clause) :
    (clausesSatisfiedC assign clauses).2 ≤ satWorkClauses assign.length clauses := by
  induction clauses with
  | nil => simp [clausesSatisfiedC, satWorkClauses]
  | cons clause rest ih =>
      have hc := clauseSatisfiedC_steps assign clause
      simp only [clausesSatisfiedC, satWorkClauses]
      split <;> (try simp only) <;> omega

theorem rangeWork_add_satWork_clauses (assignLen headerBits : Nat) (clauses : List Clause) :
    rangeWorkClauses headerBits clauses + satWorkClauses assignLen clauses =
      workClauses assignLen headerBits clauses + clauses.length := by
  induction clauses with
  | nil => simp [rangeWorkClauses, satWorkClauses, workClauses]
  | cons clause rest ih =>
      have hc := rangeWork_add_satWork assignLen headerBits clause
      simp only [rangeWorkClauses, satWorkClauses, workClauses, List.length_cons]
      omega

/-- The step count is at most the hand-written `verifyWork`, plus one step per
    clause for the second pass. -/
theorem verifyC_steps_le_verifyWork (formula : CNF) (assign : List Bool) :
    (verifyC formula assign).2 ≤ verifyWork formula assign + formula.clauses.length := by
  have hr := clausesInRangeC_steps formula.numVars formula.clauses
  have ht := clausesSatisfiedC_steps assign formula.clauses
  have hsum := rangeWork_add_satWork_clauses assign.length
    (binDigits formula.numVars) formula.clauses
  unfold verifyC
  simp only [sizedC, verifyWork]
  split
  · split <;> (try simp only) <;> omega
  · omega

/-- Each clause contributes at least one bit, its separator, to `encClauses`. -/
theorem length_le_encClauses (clauses : List Clause) :
    clauses.length ≤ encClauses clauses := by
  induction clauses with
  | nil => simp [encClauses]
  | cons clause rest ih =>
      simp only [encClauses, List.length_cons]
      omega

/-- The step-counted verifier runs in at most `(inputBits + 2) ^ 2` steps. -/
theorem verifyC_steps_quadratic (formula : CNF) (assign : List Bool) :
    (verifyC formula assign).2 ≤ (inputBits formula assign + 2) ^ 2 := by
  have h1 := verifyC_steps_le_verifyWork formula assign
  have h2 := verifyWork_quadratic formula assign
  have h3 := length_le_encClauses formula.clauses
  have h4 : encClauses formula.clauses ≤ inputBits formula assign := by
    simp only [inputBits]; omega
  have hsq : (inputBits formula assign + 2) ^ 2 =
      (inputBits formula assign + 1) ^ 2 + 2 * inputBits formula assign + 3 := by
    simp only [Nat.pow_two, Nat.add_mul, Nat.mul_add]
    omega
  omega

end PNPFormal
