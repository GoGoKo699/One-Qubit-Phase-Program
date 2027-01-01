# A phase gate in one qubit

An unknown device adds a phase to the excited level of a qubit. You can call it N times now. The data qubit arrives later. How often can you apply the gate **exactly**, using only one stored qubit and a classical record?

The optimal worst-case success is

```math
\frac{1}{1+\sin(\pi/(N+1))}.
```

For N = 32 that is about 91.32%. The protocol uses 33 possible classical labels. With completely unrestricted storage the corresponding optimum is about 96.97%. Both failure probabilities fall in proportion to 1/N. With only classical memory, exact success for an arbitrary continuous phase is zero in the worst case.

A measurement compresses a superposition of different excitation counts into the stored qubit. Its classical outcome introduces a known phase rotation that the receiver can cancel. The herald announces whether the resulting operation on the data is exact, including on inputs entangled with a reference.

## Explore the result

[Model, proof and references](science/result.md) · [Learning route](learning/README.md) · [Verification script](verification/check.py)

Run `python3 verification/check.py` with NumPy installed to verify the complete storage instrument and its successful Choi matrix for five query counts.

[Sources and connections](references/README.md) · [How to check the calculation](verification/README.md)

## The failure cost of one lost probe

Erasing one arbitrary probe raises the leading one-qubit failure constant strictly above π. Even revealing the erased bit for the converse leaves a lower bound of 3.17246 to five decimal places.

[Derivation](science/erased-program.md) · [Quantum-Phase-Gate-Erasure](https://github.com/GoGoKo699/Quantum-Phase-Gate-Erasure)

## Protecting the data on rejection

What if the receiver must give the data back in good condition when retrieval fails? With one qubit retained after N calls and free classical records, optimal exact success odds are 2√(δ(1−δ))/sin(π/(N+1)). Here δ ranges from zero to one half and bounds the conditional half-diamond distance to identity after recovery and discarding the program and records. This assumes one later input and no erasures.

[Phase-Gate-Failure-Disturbance](https://github.com/GoGoKo699/Phase-Gate-Failure-Disturbance) supplies the test on rejected data. Applying it in the memory-dependent basis gives the sharp bound. The [two-row instrument](science/gentle-retrieval.md) meets it with a conditional sign flip of probability δ. [Check both channels](verification/check_gentle.py) on a Bell input.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
