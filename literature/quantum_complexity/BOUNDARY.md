# Quantum boundary

Quantum complexity is in scope as mathematics and out of scope as an initial experiment.

No Qiskit, Cirq, CUDA-Q, PyTorch, or IBM Quantum job is authorized in the initial phase. The RTX 5090 reported by `nvidia-smi` is not used.

Orientation, not a theorem of this laboratory:

- BQP is a bounded-error quantum class. It is not known to contain NP.
- Shor's algorithm puts factoring in BQP. Factoring is not known to be NP-complete. Cook already separated the decision problem related to factoring from the NP-complete problems in the official problem statement.
- Grover's algorithm searches an unstructured space of size N in O(sqrt(N)) queries. For assignments of n bits, N = 2^n, and the bound is exponential. It is not a polynomial-time classical algorithm, and it does not show P = NP.
- A device with a fixed number of qubits does not decide arbitrary-length SAT instances.

A later quantum experiment needs its own hypothesis, a classical comparison, and a new authorization. None of those exist yet.
