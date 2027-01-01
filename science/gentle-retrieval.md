# Exact retrieval with a bound on rejection damage

Can one stored qubit implement a phase gate on demand while leaving rejected data usable? The success odds factor into a term for the memory and a term for the permitted damage.

## One input qubit, two constraints

Use at most N ≥ 1 forward calls to the unknown gate diag(1,z), with |z| = 1, before the data arrive. Allow adaptive training, one qubit across the delay, unlimited classical records and no other accessible quantum correlations across that delay. The accepted map must be the exact gate times a probability p(z), including on inputs entangled with a reference. On rejection, allow recovery, discard the program and all records, and require the normalized data channel to be within half-diamond distance δ of identity for each phase with positive rejection probability. The program can be consumed. There are no erasures or later calls.

For 0 ≤ δ ≤ 1/2, the optimal worst-case success p obeys

```math
\frac{p}{1-p}=\frac{2\sqrt{\delta(1-\delta)}}{\sin(\pi/(N+1))}.
```

The optimum uniform-phase average success is the same. The [unrestricted memory result](https://github.com/GoGoKo699/Phase-Gate-Failure-Disturbance/blob/61445421209c6b48be2018d159321cc0ae6132ef/science/branches.md) gives odds 2N√(δ(1−δ)) for one input. Thus for positive δ the retained fraction of those odds tends to 1/π as N grows. At δ = 1/2 the [one-qubit optimum with arbitrary failure](result.md) is recovered.

## Why the full coefficient matrices matter

Use the [classical branch refinement](result.md#two-shifted-requirements-on-each-classical-branch). Write v(z) for the column of powers from 0 to N. On each branch the stored vector is Wv(z) and its coefficient Gram matrix G = W†W has rank at most two. Unnormalized branches suffice. Each call increases the degree by at most one. For continuous records the finite-dimensional query instrument has a positive matrix density against its trace measure. Refining the columns of its square root gives the same representation with integrals in place of sums. This refinement is for analysis only.

Exactness forces every positive summand of the accepted Choi matrix onto the target ray. For continuous outcomes intersect the full-measure sets for a countable dense set of phases and use polynomial continuity. The accepted environmental vectors on data bits zero and one are therefore Fv(z) and zFv(z), with F having zero last column. Their Gram matrices are A = F†F and B = SAS†, where S shifts the coefficient basis forward and kills its last vector. Both are bounded above by G. The [two-row argument](result.md#a-sharp-price-for-two-rows) gives

```math
\tfrac12\lVert A-B\rVert_1 \ge s t,\qquad
s=\mathrm{Tr}(A),\qquad t=\sin(\pi/(N+1)).
```

Indeed, rank two for A would force its range to equal its shifted range, impossible for a nilpotent shift. For positive s write A = s ff† with f a unit vector ending in zero. The two nonzero eigenvalues of A−B are ±s√(1−|⟨f,Sf⟩|²). The overlap is at most cos(π/(N+1)) by the path eigenvalue bound.

A retrieval isometry including recovery leaves rejected coefficient Grams G−A and G−B on the two inputs. Let P be the mean success, summed over records, and h = 1−P. Apply the [rejected-channel test](https://github.com/GoGoKo699/Phase-Gate-Failure-Disturbance/blob/main/science/qubit-memory.md) in an eigenbasis of A−B on each record. The change of basis preserves the phase-averaged squared norms by Parseval. Over all records and basis indices the two diagonal lists have mass h each and total variation D equal to the sum of half trace norms above. This rotation is a calculation on coefficients. It requires no extra operation or memory.

Testing rejection on half a Bell pair gives mean unnormalized pass probability at least h(1−δ). Projecting each rejected output onto its input bit and using Cauchy bounds the pass probability above by half the sum of h and the square-root overlap of the lists. That overlap is at most √(h²−D²). Thus

```math
P t\le D\le 2h\sqrt{\delta(1-\delta)}.
```

This bounds worst-case success as well. It imposes no damage condition on an individual classical record. At zero tolerance always rejecting and returning the data attains the bound.

## A two-row program that protects the rejected data

For δ positive take f to be the normalized sine vector with entries proportional to sin((j+1)π/(N+1)) for j from 0 through N−1, followed by zero. Put g = Sf, A = ff†, B = gg† and let Q project onto their joint span. Now A and B have unit trace before normalization. Write

```math
H=\frac{t}{2\sqrt{\delta(1-\delta)}},\qquad
G=\frac{A+B+HQ}{2},\qquad T=\mathrm{Tr}(G)=1+H.
```

The difference A−B has eigenvalues ±t on Q. Hence the residuals R₀ = G−A and R₁ = G−B are positive, commute, and have eigenvalues (H±t)/2 in opposite order. Their positive square roots multiply to H(1−2δ)Q/2. G has rank two and strictly positive diagonal since f and g together cover every index.

Factor G = W†W with two rows. Prepare one query string per charge k with amplitude √(Gₖₖ/T). For each of the N+1 roots ξ of unity, use the storage Kraus operator whose column k is the corresponding column of W times ξ to power k divided by √((N+1)Gₖₖ). Root orthogonality gives completeness as in the [storage instrument](result.md#making-an-optimal-storage-instrument). Keep ξ and the resulting qubit Wv(ξz)/√((N+1)T).

For data bit b, leave that bit intact. On program Wx, send the following amplitudes into orthogonal flags, with the same environmental coordinates for both bits.

| Input | Accept | Reject |
|---|---|---|
| 0 | f†x | √R₀ x |
| 1 | g†x | √R₁ x |

Here each square root acts on the full vector x. The two outputs for a fixed bit have combined Gram G. They vanish on the kernel of W, so this defines an isometry on the memory qubit. The data labels keep the two bit inputs orthogonal. The extra environmental dimensions are created at retrieval.

Since g†v(ξz) = ξz f†v(ξz), cancel ξ on the excited data level **only on acceptance**. Summing the squared amplitudes over roots gives exact success 1/T for every z. On rejection each diagonal entry is multiplied by Tr(R₀)/T = Tr(R₁)/T = H/T. Root orthogonality also makes the off-diagonal multiplier the trace of the product of square roots divided by T, namely H(1−2δ)/T. This calculation includes zero-weight records without division.

The normalized rejected channel applies the Pauli Z with probability δ and otherwise acts as identity. Its half-diamond distance to identity is at most δ by convexity and at least δ on a Bell input, since the sign flip produces an orthogonal Bell state. These channel identities remain valid with any reference. No flag identifies a clean subset of the rejections.

[Check the instrument](../verification/check_gentle.py) · [Learning guide](../learning/README.md) · [Overview](../README.md)
