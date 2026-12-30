# Exact phase retrieval with a two-dimensional quantum memory

## The resource boundary

For $`|z|=1`$, the unknown oracle is the channel of $`U_z=\mathrm{diag}(1,z)`$. Use at most N ordinary forward calls before the data arrive, with $`N\ge1`$. Adaptive processing, fresh systems and arbitrary known operations are allowed. During the delay, retain a quantum register of dimension at most two and an unrestricted classical record. There is no other correlated quantum register that can be recovered later. No more calls can be made.

The accepted map on a later data qubit must equal $`p(z)U_z(\cdot)U_z^\dagger`$. Equivalently, it is exact even with an untouched reference. The failure operation is arbitrary. The maximum of the worst-case success, and also the maximum uniform-phase average success, is

```math
p_2(N)=\frac{1}{1+\sin(\pi/(N+1))}.
```

The construction uses N parallel calls and one of N+1 classical labels. We prove optimality even if classical storage and the cost of known gates are unbounded.

## Two shifted requirements on each classical branch

Define $`v(z)=(1,z,\ldots,z^N)^\top`$. Refine each classical storage outcome by revealing the discarded environment in a fixed basis. This can only help. For each refined outcome the unnormalized stored vector is

```math
\psi(z)=Wv(z),\qquad G=W^\dagger W,\qquad
\mathrm{rank}(G)\le2.
```

Indeed each query multiplies one sector by z, increasing the amplitude degree by at most one. All known operations along a fixed branch are linear on unnormalized vectors. Skipped calls can be made on the zero basis state. Summing the squared branch norms gives one for each z. Averaging on the circle therefore yields $`\sum_{\rm branches}\mathrm{Tr}(G)=1`$ by Fourier orthogonality.

For this branch let K be a contraction implementing the successful retrieval, retaining its Kraus label in an environment. Exactness of the total map implies exactness on every branch of nonzero weight. The total successful Choi matrix has rank at most one and is a sum of positive matrices. Each summand must be supported on the same one-dimensional subspace. In particular, on both computational basis states b,

```math
 K(|b\rangle\otimes\psi(z))=
 z^b|b\rangle\otimes g(z),\qquad b\in\{0,1\}.
```

There is a **common** vector $`g(z)`$, since the Kraus operators are multiples of the same unitary. The b=0 equation gives a vector polynomial of degree at most N. The b=1 equation forces its degree to be at most N−1, by equality of Fourier coefficients. All identities use the same branch, with no phase-dependent choice of basis.

For continuously distributed records the sums above are integrals. One precise way to obtain the density representation is to keep the branch outcome of the storage circuit as a quantum instrument on its N open query slots. The slots have finite-dimensional input and output spaces. The positive matrix measure of a recorded circuit is dominated by its finite trace measure. This can be seen by feeding halves of normalized Bell pairs into the open circuit in place of the oracle outputs and collecting the query inputs. Contracting those inputs and saved halves against the oracle Bell vectors restores the circuit, up to the fixed teleportation normalization for each slot. Factor the positive matrix density into columns and refine by their labels. Contracting a column with the oracle vectors gives the same polynomial form (choose the dual Bell convention so amplitudes use z). Equivalently this is a Kraus refinement using a phase-independent dominating measure. Rank-one support holds almost everywhere for each z. Intersect the full-measure sets for a countable dense set of phases and use polynomial continuity on each remaining branch. Thus the argument also covers an arbitrary classical alphabet.

Write $`g(z)=Fv(z)`$, with the last column of F zero. Let $`A=F^\dagger F`$ and let S shift the coefficient basis one place forward, killing the last basis vector. The coefficient matrix for $`zg(z)`$ is $`FS^\dagger`$. Restrict K to either basis input and compare coefficient vectors. Contractivity gives

```math
G\ge A,\qquad G\ge SAS^\dagger .
```

The branch contributes $`s=\mathrm{Tr}(A)`$ to the uniform average success. The inequalities are also sufficient. Define a contraction on the image of W by sending $`Wx`$ to $`Fx`$ on input zero and to $`FS^\dagger x`$ on input one, with the corresponding data basis label left intact. The inequalities ensure these maps are well-defined and contractive. Extend by zero on the unused subspace. Since the outputs with different data bits are orthogonal this defines one successful operation, which can be completed by a failure operation.

## A sharp price for two rows

Both ranges on the right of the inequalities lie in the range of G. The shift preserves the dimension of the range of A because this range has zero last coordinate. If A had rank two, its range would equal its shifted range. Iterating a nilpotent shift cannot preserve a nonzero subspace. Thus a contributing branch has

```math
A=sff^\dagger,\qquad \|f\|=1,\quad f_N=0.
```

The two vectors f and Sf are independent. This also rules out positive average success for a purely classical program.

Set $`B=SAS^\dagger`$. The least possible trace of a common positive upper bound is

```math
\mathrm{Tr}(B)+\mathrm{Tr}(A-B)_+
=s\left(1+\sqrt{1-|\langle f,Sf\rangle|^2}\right).
```

Indeed $`G-B\ge0`$ dominates $`A-B`$, so compressing to its positive spectral subspace gives the lower bound on the trace of $`G-B`$. Equality holds at $`G=B+(A-B)_+`$. The difference of two equal-trace rank-one matrices has opposite eigenvalues, whose magnitude follows by computing $`\mathrm{Tr}[(A-B)^2]`$.

The overlap satisfies

```math
|\langle f,Sf\rangle|
\le\sum_{j=0}^{N-2}|f_j||f_{j+1}|
\le\cos(\pi/(N+1)).
```

The last quadratic form uses half the adjacency matrix of an N-vertex path. The vectors with components $`\sin((j+1)r\pi/(N+1))`$, $`1\le r\le N`$, diagonalize it by the sine addition identity and the two zero boundary values. Thus
$`\mathrm{Tr}(G)\ge s(1+\sin(\pi/(N+1)))`$.
Summing over branches proves the upper bound for the average, and hence for the worst case.

## Making an optimal storage instrument

Use the positive first sine eigenvector

```math
f_j=\sqrt{\frac{2}{N+1}}\sin\!\left(\frac{(j+1)\pi}{N+1}\right)
\quad(0\le j\lt N),\qquad f_N=0.
```

Set $`A=ff^\dagger`$, $`B=SAS^\dagger`$, $`G=B+(A-B)_+`$ and $`t=\mathrm{Tr}(G)`$. Its support is the span of f and Sf, and every diagonal entry is positive. Factor it as $`W^\dagger W`$ with two rows. The following steps implement this choice without knowing z.

1. For k from 0 to N take one orthonormal query string with exactly k ones, for instance k ones followed by zeros. Prepare its amplitude $`\sqrt{G_{kk}/t}`$. Apply the gate on each query qubit once, then relabel the strings by k using a known isometry on their span.
2. For each (N+1)st root of unity ξ use one Kraus operator from this count register to the memory qubit, with column k given by

```math
M_\xi|k\rangle=\frac{\xi^k W|k\rangle}{\sqrt{(N+1)G_{kk}}}.
```

The sum of $`M_\xi^\dagger M_\xi`$ over the roots is the identity. The diagonal entries sum to one and the off-diagonal powers cancel. Store ξ and the resulting qubit. The joint unnormalized program for this outcome is $`Wv(\xi z)/\sqrt{(N+1)t}`$.

3. Apply the contraction above with $`F=f^\dagger`$, and on success undo the known phase ξ on the data. This leaves precisely the desired channel on that branch.

The success probability summed over outcomes is

```math
\frac{1}{(N+1)t}\sum_{\xi}|f^\dagger v(\xi z)|^2
=\frac1t,
```

again by root orthogonality. Individual labels need not be equiprobable. The accounting of **unnormalized** branches is essential to the result.

## Comparison and limits

[Sedlák and Ziman](https://arxiv.org/abs/2008.09555) obtain the unrestricted phase-gate probability $`N/(N+1)`$. At N=1 both answers are 1/2. For large N, one qubit with classical side information has failure asymptotic to $`\pi/N`$. The distinction is the per-branch rank constraint, which prevents moving the full coherent count register through the delay. [General unitary storage](https://arxiv.org/abs/1809.04552) and [storage of quantum measurements](https://arxiv.org/abs/2610.36972) use different device families.

[Late-Choice Phase Gates](https://github.com/GoGoKo699/Late-Choice-Phase-Gates) allows a delayed choice of levels. [Quantum Phase Programming Cost](https://github.com/GoGoKo699/Quantum-Phase-Programming-Cost) allows signed statistical reconstruction from clock states. Here success must physically deliver the exact operation, and a classical phase estimate alone cannot do so with positive uniform probability. The argument gives no optimal tradeoff for intermediate memory dimensions or a bounded classical alphabet.

[Overview](../README.md) · [Learning route](../learning/README.md) · [Check the examples](../verification/check.py)
