import PNPFormal.Verifier

namespace PNPFormal

/-- Bits in the binary representation of `n`.
    `Nat.log2 0 = 0`, so zero is charged one bit. This is a mathematical
    length, not a claim that Lean stores `Nat` in binary. -/
def binDigits (n : Nat) : Nat :=
  n.log2 + 1

theorem binDigits_pos (n : Nat) : 1 ≤ binDigits n := by
  simp [binDigits]

def encLits : List Literal → Nat
  | [] => 0
  | lit :: rest => binDigits lit.index + 1 + encLits rest

def workLits (assignLen headerBits : Nat) : List Literal → Nat
  | [] => 0
  | lit :: rest =>
      assignLen + headerBits + 2 + binDigits lit.index +
        workLits assignLen headerBits rest

/-- Per literal: the binary length of its index (`binDigits`) and one sign bit.
    Per clause: one separator. -/
def encClauses : List Clause → Nat
  | [] => 0
  | clause :: rest => encLits clause + 1 + encClauses rest

/-- Per literal: scan the assignment, compare the index with the declared
    variable count, and perform the polarity test. The clause separator costs one. -/
def workClauses (assignLen headerBits : Nat) : List Clause → Nat
  | [] => 0
  | clause :: rest =>
      workLits assignLen headerBits clause + 1 +
        workClauses assignLen headerBits rest

/-- Bits in the declared variable count, the clauses, the assignment, and one end marker. -/
def inputBits (formula : CNF) (assign : List Bool) : Nat :=
  assign.length + 1 + binDigits formula.numVars + encClauses formula.clauses

/-- Full-scan bit work. An implementation that returns at the first true literal
    performs at most this much work. Lookup scans the assignment from the start.

    Scope: this is a hand-written model of the work `verify` is intended to do,
    defined independently of `verify`. `Steps.lean` connects the two:
    `verifyC_steps_le_verifyWork` proves that a step-counted copy of `verify`
    takes at most `verifyWork + clauses.length` steps. -/
def verifyWork (formula : CNF) (assign : List Bool) : Nat :=
  assign.length + binDigits formula.numVars +
    workClauses assign.length (binDigits formula.numVars) formula.clauses

theorem workLits_le (assignLen headerBits : Nat) (clause : List Literal) :
    workLits assignLen headerBits clause + 1 ≤
      (assignLen + headerBits + 3) * (encLits clause + 1) := by
  induction clause with
  | nil =>
      simp [workLits, encLits]
  | cons lit rest ih =>
      simp only [workLits, encLits]
      have hkey :
          assignLen + headerBits + 2 + binDigits lit.index ≤
            (assignLen + headerBits + 3) * (binDigits lit.index + 1) := by
        rw [Nat.mul_add, Nat.mul_one]
        have hge :
            binDigits lit.index ≤
              (assignLen + headerBits + 3) * binDigits lit.index := by
          exact Nat.le_mul_of_pos_left (binDigits lit.index)
            (by omega : 0 < assignLen + headerBits + 3)
        omega
      have hassoc :
          assignLen + headerBits + 2 + binDigits lit.index +
              workLits assignLen headerBits rest + 1 =
            (assignLen + headerBits + 2 + binDigits lit.index) +
              (workLits assignLen headerBits rest + 1) := by
        omega
      have hsum :
          binDigits lit.index + 1 + encLits rest + 1 =
            (binDigits lit.index + 1) + (encLits rest + 1) := by
        omega
      rw [hassoc, hsum, Nat.mul_add]
      exact Nat.add_le_add hkey ih

theorem workClauses_le (assignLen headerBits : Nat) (clauses : List Clause) :
    workClauses assignLen headerBits clauses ≤
      (assignLen + headerBits + 3) * encClauses clauses := by
  induction clauses with
  | nil => simp [workClauses, encClauses]
  | cons clause rest ih =>
      simp only [workClauses, encClauses]
      have hclause := workLits_le assignLen headerBits clause
      have hsplit :
          (assignLen + headerBits + 3) * (encLits clause + 1 + encClauses rest) =
            (assignLen + headerBits + 3) * (encLits clause + 1) +
              (assignLen + headerBits + 3) * encClauses rest := by
        rw [Nat.mul_add]
      have hassoc :
          workLits assignLen headerBits clause + 1 +
              workClauses assignLen headerBits rest =
            (workLits assignLen headerBits clause + 1) +
              workClauses assignLen headerBits rest := by
        omega
      rw [hsplit, hassoc]
      exact Nat.add_le_add hclause ih

theorem inputBits_pos (formula : CNF) (assign : List Bool) :
    1 ≤ inputBits formula assign := by
  simp [inputBits]
  have := binDigits_pos formula.numVars
  omega

/-- Source-level quadratic bound.
    `inputBits` counts a binary encoding of the indices, one bit per assignment cell,
    clause separators, and the variable-count header. `verifyWork` charges a full
    scan of the assignment at every literal. The inequality is about those two
    functions. It is not a `TM2ComputableInPolyTime` theorem. The bound for the
    steps of `verify` itself is `verifyC_steps_quadratic` in `Steps.lean`. -/
theorem verifyWork_quadratic (formula : CNF) (assign : List Bool) :
    verifyWork formula assign ≤ (inputBits formula assign + 1) ^ 2 := by
  let A := assign.length
  let D := binDigits formula.numVars
  let S := encClauses formula.clauses
  let E := inputBits formula assign
  have hE : E = A + D + S + 1 := by
    simp [E, inputBits, A, D, S]
    omega
  have hscan : workClauses A D formula.clauses ≤ (A + D + 3) * S :=
    workClauses_le A D formula.clauses
  have hW : verifyWork formula assign ≤ A + D + (A + D + 3) * S := by
    have hdef : verifyWork formula assign = A + D + workClauses A D formula.clauses := by
      simp [verifyWork, A, D]
    omega
  have hsplit : (A + D + 3) * S = (A + D + 2) * S + S := by
    have : A + D + 3 = A + D + 2 + 1 := by omega
    rw [this, Nat.add_mul, Nat.one_mul]
  have hW2 : verifyWork formula assign ≤ (A + D + 2) * S + (A + D + S) := by
    have : A + D + (A + D + 3) * S = (A + D + 2) * S + (A + D + S) := by
      rw [hsplit]
      omega
    omega
  have hAD : A + D + S = E - 1 := by omega
  have hW3 : verifyWork formula assign ≤ (A + D + 2) * S + (E - 1) := by
    rw [← hAD]
    exact hW2
  have hfac : A + D + 2 ≤ E + 1 := by omega
  have hSle : S ≤ E := by omega
  have hmul : (A + D + 2) * S ≤ (E + 1) * E := by
    have h1 : (A + D + 2) * S ≤ (E + 1) * S := Nat.mul_le_mul_right S hfac
    have h2 : (E + 1) * S ≤ (E + 1) * E := Nat.mul_le_mul_left (E + 1) hSle
    exact Nat.le_trans h1 h2
  have hW4 : verifyWork formula assign ≤ (E + 1) * E + (E - 1) :=
    Nat.le_trans hW3 (Nat.add_le_add_right hmul (E - 1))
  have htail : (E + 1) * E + (E - 1) ≤ (E + 1) * E + (E + 1) := by
    apply Nat.add_le_add_left
    omega
  have hsq : (E + 1) * E + (E + 1) = (E + 1) * (E + 1) := by
    rw [← Nat.mul_succ, Nat.succ_eq_add_one]
  have hW5 : verifyWork formula assign ≤ (E + 1) * (E + 1) := by
    have hmid := Nat.le_trans hW4 htail
    rwa [hsq] at hmid
  rw [Nat.pow_two]
  simpa [E] using hW5

end PNPFormal
