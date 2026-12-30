# A single lost query increases the one-qubit failure constant

An arbitrary N-qubit probe receives N parallel uses of $`\mathrm{diag}(1,z)`$ with $`|z|=1`$. Immediately one site is erased, with only its position flagged. No quantum register bypasses loss. Compress the survivors to one qubit and unrestricted classical data before the input arrives. The successful channel must apply the gate exactly, also on inputs entangled with a reference. Write $`p_N`$ for the optimal minimum success over positions and phases.

**One lost site costs a strictly positive amount on the inverse-N scale.** In fact

```math
\begin{aligned}
\liminf N(1-p_N)&\ge
\pi\left[1+\frac49\left(\frac14-\frac1{\pi^2}\right)^2\right]
\approx 3.17246,\\
\limsup N(1-p_N)&\le 2\pi.
\end{aligned}
```

The first bound holds even when the erased bit is revealed to the compressor. It uses the same preparation across loss positions. The upper bound uses just the position. The exact leading constant remains open.

## A stability estimate for the memory constraint

Take positions and phases uniformly for a converse. Refine the preparation into pure components, and condition also on the lost computational bit b. Tracing an erased qubit is the sum of these two branches. Revealing b can only help. Discard its global phase $`z^b`$. Each survivor vector is a polynomial of degree at most $`N-1`$. Use unnormalized vectors, absorbing the position and preparation weights.

Refine the classical storage record to individual Kraus outcomes. We use the [two-row argument](https://github.com/GoGoKo699/One-Qubit-Phase-Program/blob/80ea5d478fb7ee5688d076785461654ffe6c1c6c/science/result.md), including its treatment of continuous records. For each branch let G be the Gram matrix of the N coefficient vectors of its stored qubit. Its trace is the average branch mass. If s is its average success mass, then for $`s>0`$ there is a unit f with $`f_{N-1}=0`$ such that, for the forward shift S,

```math
G\succeq sff^\dagger,\quad G\succeq s(Sf)(Sf)^\dagger,\quad
\mathrm{Tr}(G)-s\ge s\sqrt{1-|\langle f,Sf\rangle|^2}.
```

Indeed rank-one Choi support forces the success amplitudes on data inputs zero and one to differ by z. Contractivity thus gives domination of their coefficient Gram matrix and its shift. The successful coefficient space has zero last coordinate, so dimension two would force it to be invariant under a nilpotent shift preserving its dimension, impossible. The last inequality is the trace bound obtained by taking the positive part of the difference of the two rank-one requirements. Branches with zero success contribute only failure.

On the first $`N-1`$ coordinates put $`g_l=\sqrt{2/N}\sin((l+1)\pi/N)`$, append a zero, and set $`h^2=1-\langle g,|f|\rangle^2`$, with componentwise absolute value. Let $`a=\pi/N`$ and $`N\ge 5`$. The top two eigenvalues of half the path adjacency are $`\cos a,\cos(2a)`$. Hence

```math
|\langle f,Sf\rangle|\le (1-h^2)\cos a+h^2\cos(2a).
```

Concavity of $`\sqrt{1-x^2}`$ gives a failure lower bound per unit success of $`\sin a+(\sin(2a)-\sin a)h^2`$. Also the total variation of $`|f|^2`$ from $`g^2`$ is at most h by Cauchy–Schwarz. If $`F=1-\sum s`$ is average failure and $`H=\sum s h^2`$, summing gives

```math
F\ge(1-F)\sin a+(\sin(2a)-\sin a)H.
```

## Two profiles must share one probe

Sample a computational string from the original probe probabilities, choose a uniform site and let x be the original weight divided by N. Conditional on the string, the erased bit has mean x. Thus

```math
\mathbb E\,T_b(x)=0,\qquad T_b(x)=(b-x)\,\mathrm{sgn}(x-1/2)
```

with sign zero at equality. The same expectation results from summing $`G_{ll}T_b((l+b)/N)`$ over survivor charges l and all branches. Completeness of storage preserves the squared norm of each coefficient separately. This is the [erased-site charge identity](https://github.com/GoGoKo699/Quantum-Phase-Gate-Erasure/blob/730a023e0a19501a1ed1fdee2565b53804021aad/science/maximal-batch.md), with no assumption of symmetric probes.

Replacing the Gram diagonals by $`s|f_l|^2`$ loses at most F in the expectation, since the discarded diagonal is nonnegative with total mass F and $`|T_b|\le1`$. For either b the range of $`T_b`$ has length at most $`3/2`$. Replacing $`|f|^2`$ by $`g^2`$ therefore costs at most $`(3/2)\sum s h`$. But for **both** b the sine expectation tends to

```math
\int_0^1 2\sin^2(\pi x)T_b(x)\,dx
=-\int_0^1 2\sin^2(\pi x)|x-1/2|\,dx
=-\left(\frac14-\frac1{\pi^2}\right)=-c .
```

The possible one-step displacement of the sign jump changes the Riemann limit by zero. Consequently $`(1-F)(c-o(1))\le F+(3/2)\sqrt{(1-F)H}`$. Along every subsequence with bounded NF, failure tends to zero and $`\liminf H\ge4c^2/9`$. The stability estimate proves the lower bound. Worst-case failure dominates the average, so the bound applies also to protocols approximating the optimum within $`o(1/N)`$.

## A position-only construction

Prepare two independent lossless sine programs of length $`\lfloor N/2\rfloor`$, with any remaining site queried in zero. Use the flag to select one intact block. Perform its one-qubit compression only after the erasure, discard the other block and use the selected label for exact retrieval. Success is $`1/(1+\sin(\pi/(\lfloor N/2\rfloor+1)))`$ for every loss and phase. This proves the upper bound without a hidden bit or protected memory.

For background see John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), 2018, §§2.1–2.3. Follow a positive Choi summand through erasure and then through compression. The individual success masses must be added before normalizing.

[Overview](../README.md)

[Companion analysis in Quantum-Phase-Gate-Erasure](https://github.com/GoGoKo699/Quantum-Phase-Gate-Erasure/blob/main/science/erased-program.md). Average the missing bit over all positions at fixed charge. Explain why the two conditional profiles cannot both equal the lossless profile.

[Reproduce the finite checks](../verification/check_erased_program.py). The calculation tests examples and constants. The asymptotic conclusions use the proof above.
