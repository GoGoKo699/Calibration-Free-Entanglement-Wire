# Bell fidelity with a finite calibration interval

Accepting more measurement records increases the yield if the endpoints can tolerate infidelity. For the single-copy Ising wire, helper $`X`$ measurements give an explicit acceptance rule using only the known calibration interval. A separate converse bounds the fidelity that any separable success map can deliver at a given success probability. Fidelity here is squared overlap with a fixed Bell state after all record-dependent local corrections.

## Accepting records with nearly equal amplitudes

Label each term in the Ising expansion by its binary edge history $`e=(e_1,\ldots,e_N)`$. A helper $`X`$ record gives all differences $`e_j\oplus e_{j+1}`$, so it specifies two complementary histories whose weights are $`k`$ and $`N-k`$. These two terms have complementary basis bits at each endpoint. They have amplitude magnitudes $`|\cos\gamma|^{N-k}|\sin\gamma|^k`$ and $`|\cos\gamma|^k|\sin\gamma|^{N-k}`$.

Assume first that the calibration interval contains no zero of $`\sin\gamma\cos\gamma`$. In particular, the sign of $`\tan\gamma`$ is known. For either representative history the parties know the relative phase of the two terms from $`N,k`$ and that sign, since the amplitude ratio is $`(i\tan\gamma)^{N-2k}`$. Single-qubit bit flips in the $`X`$ basis and a phase correction take the two endpoint components to $`|00\rangle_X`$ and $`|11\rangle_X`$ with nonnegative coefficients. The resulting conditional Bell fidelity is

```math
F_k(\gamma)=\frac12+\frac{1}{2\cosh\!\big((N-2k)\log|\tan\gamma|\big)}.
```

Let $`\Lambda=\sup_\gamma|\log|\tan\gamma||`$ over the promised interval. Accept precisely the records with $`|N-2k|\le h`$, where the threshold $`h\ge0`$ is fixed in advance. Every accepted record has fidelity at least $`\tfrac12+[2\cosh(h\Lambda)]^{-1}`$ when $`\Lambda`$ is finite. For a target $`F_0>1/2`$ and $`\Lambda>0`$, one may take $`h=\Lambda^{-1}\operatorname{arcosh}((2F_0-1)^{-1})`$, with the acceptance test applied to integer $`k`$. The probability of acceptance at each angle is

```math
q_h(\gamma)=\sum_{k:\,|N-2k|\le h}
  \binom Nk \cos^{2(N-k)}\!\gamma\,\sin^{2k}\!\gamma.
```

The sum counts each history's probability once. For a helper record its two terms have orthogonal endpoint basis states and contribute additively to that record's probability. The threshold $`h=0`$ is the exact protocol. If $`|\tan\gamma|=1`$ is known exactly, every record can be accepted at fidelity one.

## A fidelity and yield bound for all local operations

For any fixed $`\gamma`$, consider a separable trace-nonincreasing success map to the two endpoint qubits. Include the local corrections in the map and refine it into product Kraus operators indexed by $`\ell`$. Write each refined pure endpoint output as a $`2\times2`$ coefficient matrix $`M_\ell`$, whose squared Frobenius norm is its branch probability $`p_\ell`$. The success probability is $`q=\sum_\ell p_\ell`$. Linearity of overlap in the output density matrix gives the same average conditioned fidelity $`F`$ even if the refined outcomes are never announced.

If the singular values of $`M_\ell`$ are $`s_1,s_2`$, its unnormalized overlap with any Bell state is at most $`(s_1+s_2)^2/2=p_\ell/2+|\det M_\ell|`$. This follows by bounding its overlap amplitude by the sum of the singular values divided by $`\sqrt{2}`$. Thus

```math
q(2F-1)\le 2\sum_\ell |\det M_\ell|.
```

Let $`A_\ell,B_\ell`$ be the endpoint Kraus matrices and $`(a_{j,\ell},b_{j,\ell})`$ the helper bras in the $`X`$ basis. The edge transfer matrix is $`\operatorname{diag}(\cos\gamma,i\sin\gamma)`$. The helper transfer matrix has diagonal entries $`a_{j,\ell}`$ and off-diagonal entries $`b_{j,\ell}`$. Taking the transfer determinant gives

```math
|\det M_\ell|
=|\cos\gamma\sin\gamma|^N\,
  |\det A_\ell|\,|\det B_\ell|\prod_{j=1}^{N-1}|a_{j,\ell}^2-b_{j,\ell}^2|.
```

For a $`2\times2`$ matrix $`A`$, $`|\det A|\le\operatorname{Tr}(A^\dagger A)/2`$ by the arithmetic–geometric mean inequality on its squared singular values. For a helper, $`|a^2-b^2|\le |a|^2+|b|^2`$. The product of these effect traces is the trace of the global product effect. The success effects sum to at most the identity with trace $`2^{N+1}`$. Accounting for the two factors of $`1/2`$ from the endpoint inequalities yields

```math
q(2F-1)\le |\sin 2\gamma|^N.
```

At $`q=1`$ this gives the optimal deterministic average fidelity $`(1+|\sin 2\gamma|^N)/2`$ on an interval of known sign of $`\tan\gamma`$. Accepting all $`X`$ records and making the local phase corrections above attains it at every angle of that interval. Each record contributes half its probability plus the product of its two amplitude magnitudes, which is $`|\cos\gamma\sin\gamma|^N`$. There are $`2^{N-1}`$ records. The converse applies also to heralding and to other calibration intervals. It constrains the finite-infidelity frontier without supplying a matching protocol at all values of $`q`$.

For independent phase groups on the same path, the determinant proof gives $`q(2F-1)\le\prod_g |\sin 2\gamma_g|^{N_g}`$. In the record test, the argument of the hyperbolic cosine becomes $`\sum_g (N_g-2k_g)\log|\tan\gamma_g|`$, where $`k_g`$ is the weight of the representative history in group $`g`$. If the signs are known, local phase correction uses only that history and the signs, and the sum of the groupwise absolute bounds gives a sufficient acceptance test.

## Taking the exact-fidelity limit

Fix the path and the promised open interval or open set of independent phases. For $`\epsilon\ge0`$, let $`q_\epsilon^*(\gamma)`$ be the supremum success probability at angle $`\gamma`$ over protocols promising conditional Bell fidelity at least $`1-\epsilon`$ throughout the promised set. Use the unconditional inequality on the successful output, so a zero-probability output at some angle imposes no condition. Then $`q_\epsilon^*`$ converges uniformly to the exact yield as $`\epsilon\downarrow0`$.

To see this, allow the larger class of separable success maps. Their Choi matrices form a compact set because separability and the trace-nonincreasing constraints are closed in finite dimension and the trace is bounded by the input dimension. Any sequence with infidelity tending to zero has a convergent subsequence of Choi matrices. On an input state $`\rho_\gamma`$, the fidelity requirement can be expressed as

```math
\operatorname{Tr}\big[(I-\Phi)\mathcal S_\epsilon(\rho_\gamma)\big]
\le \epsilon\operatorname{Tr}\big[\mathcal S_\epsilon(\rho_\gamma)\big],
```

where $`\Phi`$ is the target Bell projector. Every subsequential limit thus has exact Bell output on success throughout the promise. The exact separable-operation bound applies to that limit and is attained by the local $`X`$ protocol. Convergence of the Choi matrices gives uniform convergence of the success probabilities over all input density matrices. A sequence with success probabilities bounded away above the exact yield at any choice of angles would contradict the bound on its limiting map. The exact protocol also gives a lower bound at every $`\epsilon`$, proving convergence for the original local operations as well.

The limit holds at fixed path length and fixed calibration set. It leaves open the optimal yield at nonzero infidelity and the dependence on path length when the calibration interval shrinks.
