# What counts as a stored program?

[Project](../README.md) · [Argument](../science/result.md) · [Examples](../verification/README.md)

## Reading bridge

Start with John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), 2018, chapters 2 and 3.

A heralded branch of an instrument is trace nonincreasing. Exact success forces its Choi support onto a single ray. Keeping a classical label creates many such constraints, each with just a two-dimensional coherent program.

The first 8 steps establish the objects needed to ask **what counts as a stored program?** The remaining 22 develop the argument for **how do exact branches restrict the phase harmonics?** Each step uses the preceding conclusions. The last step tests where the result applies.

## Foundations

Use the reading above and the [problem statement](../README.md).

**M01** · Write the unknown channel as a diagonal unitary on a circle.

**M02** · Use a Bell input to express reference-preserving exactness.

**M03** · Separate the data arrival time from the training calls.

**M04** · Count quantum and classical memory independently.

**M05** · Show that a skipped call can act on the zero basis state.

**M06** · Express an unnormalized adaptive branch as a vector polynomial.

**M07** · Refine an environment into classical branch labels.

**M08** · Derive the storage normalization by averaging Fourier modes.

## How do exact branches restrict the phase harmonics?

Follow the [construction and proof](../science/result.md), then compare the [finite check](../verification/check.py).

**M09** · Use Choi support to constrain each successful Kraus operator.

**M10** · Check the off-diagonal coherence of the successful data map.

**M11** · Show why the common success vector loses one polynomial degree.

**M12** · Represent multiplication by the phase as a truncated shift.

**M13** · Build the two coefficient Gram matrices.

**M14** · Derive the simultaneous positive upper bounds from contractivity.

**M15** · Prove that the Gram bounds define valid contractions on the program space.

**M16** · Exclude a nonzero shift-invariant subspace using nilpotence.

**M17** · Deduce the classical-only obstruction.

**M18** · Reduce a contributing qubit branch to one coefficient vector.

**M19** · Bound the trace of a common upper matrix using a spectral projector.

**M20** · Diagonalize the difference of the two rank-one matrices.

**M21** · Identify the path quadratic form for the shifted overlap.

**M22** · Verify the discrete sine eigenvectors and the boundary values.

**M23** · Evaluate the exact success bound at N equal to one and two.

**M24** · Construct the optimal two-row factor and its count distribution.

**M25** · Choose one orthogonal query string for each excitation count.

**M26** · Check completeness of the root-of-unity storage instrument.

**M27** · Derive the conditional qubit state without normalizing the outcome.

**M28** · Recover the gate and cancel the known phase offset.

**M29** · Verify both flags on half a Bell pair. Explain why correcting the classical phase on rejection would change the [rejected channel](../science/gentle-retrieval.md).

**M30** · Compare the asymptotic failure to unrestricted coherent storage. With positive fixed damage tolerance, derive the limiting ratio of success odds.

**Application.** Use the second path eigenvalue to bound the distortion of a nearly optimal program. [Check the argument](../science/erased-program.md).

[Return to the result](../README.md)

## The failure cost of one lost probe

Read John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge, 2018, §§2.1–2.3. Use the second path eigenvalue to bound the distortion of a nearly optimal program. Then follow the [joint argument](../science/erased-program.md).

## Checking both flags

Use Watrous, [Chapter 2, §2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf), to write a Choi matrix for each flag. In [Chapter 3, §3.3.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf), connect the completely bounded trace norm to an experiment with a reference. Apply this to the [rejected channel](../science/gentle-retrieval.md). Its populations pass unchanged. Why does the sign of a Bell superposition detect the whole damage? Test the answer with [the instrument check](../verification/check_gentle.py).
