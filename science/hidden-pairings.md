# Which bond pairings can share a readout?

Change one assumption of the [open Ising wire](model.md). Number the N = 2m bonds, where m is positive. Each calibration group is a pair of bonds but the perfect matching is hidden. The apparatus knows a nonempty family of possible matchings. Within each matching the m angles vary independently on an open box. The same protocol and heralds must be exact on **every** box. Require positive probability for generic angles of each matching. A zero of a sine or cosine can force zero yield.

Draw a graph on the **bond indices**, joining two indices if they are paired in any admissible matching.

**Common-readout theorem.** An exact common protocol with positive generic yield exists if and only if this graph is bipartite. If it has h connected components and is bipartite, a single local X measurement per helper gives probability

```math
2^h\prod_{g=1}^m |\cos\gamma_g\sin\gamma_g|^2 .
```

This is an achievable probability. Necessity holds for separable success operations over individual sites.

## Using a coloring

Run the [complementary-string decoder](exact-local-yield.md). Accept exactly when the reconstructed bond string is a proper two-coloring of the graph. Its complement is then proper as well. Each has exactly one occupied bond in every true pair and equal complex amplitude for all allowed angles. The measured parity fixes the endpoint correction without learning the matching. Each component supplies two choices. There are thus $`2^h`$ orthogonal bond terms, or half that many measurement records. Their squared amplitudes give the formula.

For four bonds the first two of the matchings 12/34, 13/24 and 14/23 give a four-cycle. Their common strings are 0110 and 1001. Adding the third makes the graph complete and eliminates every common readout.

## Why a general adaptive readout still needs colors

Refine the corrected success map into product Kraus operators as in the [determinant proof](exact-local-yield.md). Some leaf has a nonzero Bell output somewhere. Up to the common cosine product, its amplitude matrix is

```math
A D_1 U_1D_2\cdots U_{N-1}D_N B^{\mathsf T},
\quad D_i=\mathrm{diag}(1,t_i),
\quad U_j=a_jI+b_j X,
```

where the helper bra has X-basis entries $`a_j,b_j`$ and the X in the formula swaps the two virtual indices. The formal variables are $`t_i=i_{\rm im}\tan\gamma_{g(i)}`$ with the imaginary unit denoted by $`i_{\rm im}`$. Work first off cosine zeros. Since a nonzero Bell coefficient matrix is invertible, all A, B and helper matrices on this leaf are invertible, independently of the matching.

Under each matching identify the variables pairwise. Exactness says this polynomial matrix lies in the fixed Bell line, by positivity of every Kraus contribution. The open box gives polynomial identities by varying one variable at a time. Its determinant is a nonzero constant times the product of squared pair variables. In particular this same leaf cannot be identically zero for a different matching. Setting any one pair variable to zero forces the **whole** coefficient matrix to vanish because every nonzero element of the Bell line has rank two.

For any possible pair $`u\lt v`$, set the other variables formally to one. Strip off the invertible exterior factors. What remains is

```math
P U_u\cdots U_{v-1}P=0,\qquad P=\mathrm{diag}(1,0).
```

All the U's are simultaneously diagonal in the symmetric and antisymmetric basis. The two nonzero eigenvalues of their intervening product must sum to zero by this equation. Define

```math
z_1=1,\qquad z_i=\prod_{j\lt i}\frac{a_j+b_j}{a_j-b_j}.
```

It follows that $`z_v=-z_u`$ on every graph edge. An odd cycle would force a nonzero prefix ratio to equal its negative. This proves necessity without assuming the measurement is a Pauli measurement. The formal substitution uses polynomial continuation rather than physical angles outside the promise.

## Advice before the measurements

Suppose a helper knowing only the matching sends one deterministic message from a fixed alphabet of size L. All perfect matchings are possible. Optimize for exactness and positive generic success for each, without specifying a minimum probability. Each message class must admit a coloring. Conversely any cover by colorings gives messages by choosing the first compatible one.

A useful coloring has m bonds of each color since it covers a perfect matching. It covers exactly m! matchings. Dividing the total matching count by this number and constructing a cover gives

```math
2^{-m}\binom{2m}{m}\le L_{\min}\le2^{m-1}.
```

For the upper bound fix a reference matching and list all its proper colorings modulo global flip. Its union with any true matching consists of even alternating cycles and shared edges. One of the listed colorings therefore works. Sending that coloring suffices even though the receiver never learns which edges formed the actual pairs.

The fixed-length bit cost lies between $`m-\tfrac12\log_2(\pi m)+o(1)`$ and m−1 by Stirling. The single coloring decoder may have exponentially small probability. This is a threshold for positive yield only. The [oriented phase-gate comparison](controlled-phase.md) concerns a different change to the preparation.
