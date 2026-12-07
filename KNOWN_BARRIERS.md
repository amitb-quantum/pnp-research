# Known barriers

These are limits on classes of proof techniques. They are not a proof that P differs from NP, and they are not a ban on every future argument. A candidate proof has not escaped a barrier merely because nobody has yet classified it.

Sources inspected for this note are listed in `literature/SOURCE_REGISTER.md`. The original Baker–Gill–Solovay, Razborov–Rudich, and Aaronson–Wigderson papers were not opened in this session. The accounts below follow Cook's official problem statement and Aaronson's 2017 survey, both of which were retrieved and read.

## Relativization

A technique relativizes if it remains valid when both the machine and the language can query the same arbitrary oracle. Baker, Gill, and Solovay showed that there is an oracle relative to which P equals NP, and there are oracles relative to which the classes differ. Cook records the collapse direction and notes that a generic oracle separates the classes. Diagonalization-and-reduction arguments of the kind that prove hierarchy theorems continue to work in the presence of an arbitrary oracle. Because the P versus NP question does not have the same answer for every oracle, no technique that relativizes can by itself answer the unrelativized question.

This does not forbid every proof. Non-relativizing arguments exist elsewhere in complexity theory. Cook cites interactive proofs as an example: IP = PSPACE does not relativize.

## Natural proofs

Razborov and Rudich isolated a pattern in many circuit lower bounds. In the form summarized by Aaronson from their paper, a natural proof that functions lie outside a circuit class C supplies a test, running in time polynomial in the size of the truth table, with two features:

- Constructivity: the test is efficient in the length of the truth table.
- Largeness: the test accepts a noticeable fraction of all Boolean functions.

Usefulness, in their framework, is that the test is strong enough to be aimed at a pseudorandom function family. Under the assumption that pseudorandom generators secure against that test exist, no such natural proof can show that those generators need large circuits. Those generators are known under standard cryptographic hardness assumptions, including hardness of factoring in the usual constructions. The barrier is therefore conditional. It is not an unconditional theorem that no circuit lower bound of any kind can be proved.

Aaronson is explicit that the barrier did not stop lower bounds for restricted classes, and that diagonalization evades it while typically failing relativization instead. A proof that merely avoids one of the two barriers can still fall to the other.

## Algebrization

Arithmetization, as used for IP = PSPACE, escapes ordinary relativization. Aaronson and Wigderson showed that it still relativizes in a stronger sense. An algebraic oracle gives access not only to a Boolean function but also to a low-degree extension of that function over a finite field. Techniques that remain valid for every algebraic oracle are said to algebrize.

Aaronson's survey states their theorem that there exists an algebraic oracle relative to which P = NP, and therefore a proof of P ≠ NP must use a non-algebrizing technique. The survey also states an algebraic oracle relative to which NEXP is contained in P/poly, so a proof of the opposite inclusion needs a non-algebrizing technique as well. The same survey notes later repairs and rephrasings by Impagliazzo, Kabanets, and Kolokolova and by Aydınlıoğlu and Bach. Those later papers were not opened here. The consequence used by this laboratory is the one Aaronson states: an argument that algebrizes cannot be the whole of a proof that P ≠ NP.

## Failure modes that are not deep barriers

The following mistakes are rejected on sight. None of them is a substitute for the three barriers above, and avoiding them does not overcome those barriers.

- Treating exhaustive search of one algorithm as a lower bound for every algorithm.
- Concluding that every algorithm is slow because one implementation was slow.
- Extrapolating a finite runtime plot to an asymptotic theorem.
- Hiding an exponential cost in preprocessing, in an oracle, or in a solver call.
- Treating arbitrary-precision arithmetic as constant time.
- Confusing a polynomial in a numeric value with a polynomial in the number of bits of that value.
- Treating a randomized algorithm as a deterministic one.
- Treating nonuniform circuits and uniform Turing machines as interchangeable.
- Inferring P = NP from a polynomial algorithm for 2-SAT, Horn-SAT, bounded-treewidth SAT, or any other restricted family.
- Inferring that a quantum algorithm places NP-complete problems in P. Shor's algorithm is not a SAT algorithm. Grover's algorithm is a quadratic query speedup, not a polynomial-time classical algorithm.
- Inferring P ≠ NP from the assumption that a cryptosystem is secure.

Every later candidate argument gets a barrier note. "Not yet classified" is not "barrier escaped."
