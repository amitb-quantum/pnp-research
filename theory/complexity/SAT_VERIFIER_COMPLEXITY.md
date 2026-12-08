# Cost of the SAT witness verifier

This note states the cost model used by `PNPFormal.verifyWork`, the step-counted verifier in `Steps.lean` that connects that model to `verify`, and the theorems that were machine-checked. None of them is a Turing-machine theorem.

## What is being bounded

`verify` in `formal/PNPFormal/PNPFormal/Verifier.lean` is a Boolean function. Termination of that function does not, by itself, give a polynomial time bound. Lean's evaluator is not the machine in the cost model.

The bound is about a second function, `verifyWork`, defined in `Cost.lean`. That function walks the same data the verifier reads and adds an explicit charge at each step. The inequality

```text
verifyWork formula assign ≤ (inputBits formula assign + 1) ^ 2
```

is `PNPFormal.verifyWork_quadratic`. It holds for every formula and every assignment list, including malformed ones. It does not say that the Lean kernel performs that many reductions.

## Data

Variables are zero-based. A literal is an index together with a polarity bit. A clause is a list of literals. A CNF value is a declared variable count plus a list of clauses. A candidate assignment is a list of Booleans.

The Python package uses one-based DIMACS variables and rejects an out-of-range literal when the formula is constructed. The Lean verifier accepts a declaration that may contain a bad index and rejects it during the check. DIMACS variable `k` corresponds to Lean index `k - 1`. The two checkers agree on the intended total assignments of a well-formed formula. They are not the same program, and this note does not claim a proved translation between them.

## Encoding length

`binDigits n` is `n.log2 + 1`. Because `Nat.log2 0 = 0`, zero is charged one bit. For a positive integer this is the number of bits in its binary representation. It is a mathematical length. It is not a claim about how the Lean runtime stores `Nat`.

`inputBits formula assign` is the sum of:

- one bit for each cell of the assignment list;
- one end marker;
- `binDigits formula.numVars`, the header;
- for each literal, `binDigits` of its index, plus one sign bit;
- one separator bit for each clause.

There is no separate preprocessing pass. Empty clause lists contribute no clause bits. An empty clause still contributes its separator.

## Work

Lookup is sequential. `lookup` walks the assignment from the head of the list. An index past the end returns `none`. The cost model does not assume a unit-cost random-access array.

For each literal, `workLits` charges:

- `assign.length`, for a full scan of the assignment from the start;
- `binDigits formula.numVars`, for reading the header while testing the index bound;
- two further steps, for the polarity test and the control around it;
- `binDigits` of the literal index, for reading that index.

Each clause adds one step on top of its literals. The formula adds the assignment length and the header once more, for the length check.

`verifyWork` always charges the full scan. Until decision D025 the claim that an early-exit implementation does at most this much work was only an informal comparison. It is now a Lean theorem for the Lean verifier; see the next section. The Python `verification_steps` remains an informal comparison.

## The step-counted verifier

`verifyWork` is defined separately from `verify`, so `verifyWork_quadratic` alone does not bound the work `verify` does. `Steps.lean` adds a step-counted copy. Each function with a `C` suffix mirrors one function of `Verifier.lean`: same recursion, same short-circuiting `&&` and `any`, same early exit. It returns the original's result with a step count. Charges:

- `lookupC`: one step per call, including the call that returns;
- `sizedC`: one step per assignment cell for the length, plus `binDigits numVars` for the comparison;
- `literalInRangeC`: `binDigits` of the index plus `binDigits numVars`;
- `evalLiteralC`: the lookup's steps plus one polarity step;
- `clausesInRangeC` and `clausesSatisfiedC`: one step per clause visited.

Proved:

```text
(verifyC formula assign).1 = verify formula assign                                  -- verifyC_result
(verifyC formula assign).2 ≤ verifyWork formula assign + formula.clauses.length    -- verifyC_steps_le_verifyWork
(verifyC formula assign).2 ≤ (inputBits formula assign + 2) ^ 2                    -- verifyC_steps_quadratic
```

The `+ clauses.length` term exists because both passes visit each clause, while `verifyWork` charges one separator per clause. The quadratic bound follows from `verifyWork_quadratic` and `clauses.length ≤ encClauses ≤ inputBits`.

The first theorem fixes what the counted program computes. It does not by itself fix what it charges: a step count in Lean is a definition. Faithfulness of the charges is checked by reading each `C` function against its original, which is local and mechanical, where previously `verifyWork` had to be compared with the whole verifier at once.

## Arithmetic and memory

The charges above are the model. Addition and multiplication used inside the proof of the inequality are the arithmetic of the statement. They are not an extra hidden loop inside `verify`. Comparing an index with `numVars` is charged as a read of the header bits, not discharged by an unproved constant-time primitive.

Memory is the list walk. A RAM model in which an index of bit length `O(log N)` can be followed in unit time would assign a smaller charge to lookup. That RAM bound is not what was proved. Under the sequential model the proved bound is quadratic in `inputBits`.

## Classification

| Claim | Status |
|---|---|
| `verifyWork ≤ (inputBits + 1)^2` for the functions defined above | Machine-checked. Axioms printed: `propext`, `Quot.sound` |
| `verifyC` returns exactly `verify` | Machine-checked. Axioms printed: `propext` |
| Steps of `verifyC` ≤ `verifyWork + clauses.length` ≤ `(inputBits + 2)^2` | Machine-checked. Axioms printed: `propext`, `Quot.sound` |
| The charges of each `C` function match the operations of its original | By inspection of `Steps.lean` |
| The same bound interpreted as the number of Lean kernel reductions | Not claimed |
| `TM2ComputableInPolyTime` for this verifier | Not proved |

`Quot.sound` is a standard Lean kernel axiom. It is not a hypothesis about SAT. The concrete Boolean examples in `Verifier.lean` depend only on `propext`. The development contains no `sorry`, no `admit`, and no axiom declared in this repository. `#print axioms` does not list `sorryAx` or `Classical.choice`.

## The Turing-machine gap

Mathlib's `TM2ComputableInPolyTime`, in `Mathlib.Computability.TuringMachine.Computable` at revision `c5ea00351c28e24afc9f0f84379aa41082b1188f`, is a statement about a TM2 program: encodings of the input and output, and a `Polynomial ℕ` bound on the number of `step` calls. The module header's documented example is the identity function.

This phase did not construct a TM2 program for `verify`, did not define a tape alphabet for CNF plus an assignment, and did not prove that a machine implements the list walk. Those three obligations are independent of the quadratic inequality above. Importing the Mathlib definition would not discharge them. The identity machine does not encode a formula.

So `verifyWork_quadratic` and `verifyC_steps_quadratic` stay polynomial bounds in an explicit sequential bit-cost model. A formal polynomial-time Turing-machine result for this verifier is unresolved.
