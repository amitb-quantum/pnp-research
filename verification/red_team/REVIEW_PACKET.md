# Review packet

No candidate proof exists. This file is the checklist a later packet must contain. Agreement from another model is not verification.

A packet needs:

- The proposition, with every quantifier written.
- Definitions copied from `theory/definitions/core_definitions.md`, or an explicit deviation.
- The argument, including the steps that are still open.
- The sources actually inspected, from `literature/SOURCE_REGISTER.md`.
- Every assumption, marked as a foundational axiom, a published theorem, or a hypothesis of this laboratory.
- Experimental files, with seeds and checksums, labeled EMPIRICAL if they are only runs.
- A barrier paragraph against relativization, natural proofs, and algebrization.
- The Lean status: no `sorry`, the output of `#print axioms`, and a sentence saying whether the formal statement matches the English sentence.
- The command that reproduces the check.

Reviewers are asked to look for counterexamples, hidden assumptions, quantifier errors, circular reasoning, incorrect reductions, hidden exponential costs, invalid induction, unjustified asymptotics, contradictions with hierarchy theorems or with Cook's propositions, misuse of uniformity, and a formal statement that is weaker than the prose.

Do not send a packet to a person or an institution unless the principal investigator authorizes the contact.
