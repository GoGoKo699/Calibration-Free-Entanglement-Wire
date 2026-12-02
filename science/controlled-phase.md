# Controlled phases and unknown endpoint rotations

A controlled phase can include single-site rotations that depend on the same unknown angle as the interaction. Their placement changes the exact Bell yield. A consistently oriented controlled phase has the same optimal yield as the Ising wire, because its two endpoint rotations cancel on every successful output before the endpoint filters. A uniform controlled phase on $`|11\rangle`$ has zero yield at every positive length.

Both comparisons use a single copy on an open path with $`N\ge 1`$ edges, one qubit per site and input $`|+\rangle^{\otimes (N+1)}`$. The angle ranges over a nonempty open interval and every local operation is independent of its value. The endpoints are fixed. The parties may exchange classical messages and use local ancillas, and have no shared entanglement, quantum communication or extra copies. Success is heralded and requires an exact Bell pair, with all attempts in the probability denominator. The upper bounds also hold for separable success maps, by refining their product Kraus operators.

## What an exact successful branch requires

Write $`u=e^{i\phi}`$. In the computational basis let $`T(u)_{xy}`$ be the phase assigned by one gate to adjacent bits $`x,y`$. A product Kraus operator has a bra $`(a_j,b_j)`$ at helper $`j`$ and endpoint maps $`A,B`$. Write $`D_j=\operatorname{diag}(a_j,b_j)`$. Up to the input normalization, the endpoint coefficient matrix before its local maps is

```math
P(u)=T(u)D_1T(u)\cdots D_{N-1}T(u),\qquad M(u)=A P(u) B^{\mathsf T}.
```

If a success record groups multiple operators, purity of the corrected Bell output makes every nonzero refinement proportional to it. A branch that ever produces a Bell pair has invertible endpoint maps and nonzero $`a_j b_j`$ at every helper. In both gate families below, $`\det T(u)=\pm(1-u)`$, so $`\det M(u)=d(1-u)^N`$ with $`d\ne0`$.

Maximal entanglement gives $`\|M(u)\|_{F}^{2}=2|\det M(u)|`$ on the angular interval. Squaring yields an identity of trigonometric polynomials, which extends to the full unit circle. Both sides before squaring are nonnegative, so the original equality extends as well. Near $`u=1`$, the squared norm vanishes to twice the least order of vanishing of the entries of $`M(u)`$. The right side vanishes to order $`N`$. Thus $`N=2m`$ is even and every entry is divisible by $`(1-u)^m`$.

Let $`Q(u)=M(u)/(1-u)^m`$. Its determinant is the nonzero constant $`d`$. The squared singular values of $`Q(u)`$ are both $`|d|`$ on the unit circle, so $`Q(u)^{-1}=|d|^{-1}Q(u)^\dagger`$ there. The left side is polynomial by the adjugate formula and the right side has only nonpositive Laurent powers. They can agree only if $`Q`$ is constant. Invertibility of $`A,B`$ then gives

```math
P(u)=(1-u)^m C
```

for a constant invertible matrix $`C`$. This requirement also follows if one merely demands maximal entanglement at every angle, allowing the Bell orientation to be unspecified.

## Consistently oriented controlled phases

Garrett and Feder use $`\mathrm{CSX}_\phi=\operatorname{diag}(1,1,u,1)`$, oriented from site $`j`$ to site $`j+1`$. This gate applies the phase on $`10`$, so

```math
T_{\mathrm{oriented}}(u)=\begin{pmatrix}1&1\\u&1\end{pmatrix}.
```

The entries of $`P(u)`$ sum over binary paths with specified endpoint bits. A term contributes a power of $`u`$ for every descent $`10`$. For endpoint bits $`01`$, the number of ascents exceeds the number of descents by one. In $`2m`$ edges there can therefore be at most $`m-1`$ descents. This entry has degree below $`m`$ and its coefficient in $`C`$ vanishes. For endpoint bits $`10`$, every path has at least one descent. This entry has zero constant coefficient and its coefficient in $`C`$ vanishes too. Thus $`P(u)`$ is diagonal on every successful branch, before the endpoint maps.

The phase generator of a directed gate is $`(I-Z_j)(I+Z_{j+1})/4`$. In the sum of generators the linear terms cancel at the helper sites. For the full chain, the resulting state is the Ising state at $`\gamma=-\phi/4`$, followed by the opposite endpoint rotations $`e^{-i\phi Z_0/4}`$ and $`e^{i\phi Z_N/4}`$, up to a global phase. On a diagonal endpoint coefficient matrix, the two rotations cancel. Every exact successful branch for the oriented chain therefore gives an exact successful branch of identical probability on the Ising wire with the same local maps. Its optimal success probability is

```math
p_{\mathrm{oriented}}(\phi)=
\begin{cases}
\displaystyle\frac{\binom{N}{N/2}}{2^N}\,|\sin(\phi/2)|^N, & N\text{ even},\\[4pt]
0, & N\text{ odd}.
\end{cases}
```

The Ising upper bound supplies the converse. Helper $`X`$ measurements attain it because the successful outcomes give $`|\Phi^+\rangle`$ or $`|\Phi^-\rangle`$, on which the same endpoint rotations cancel. Garrett and Feder give this constructive common-angle protocol and its probability in Sections 2.2–2.3 and Eq. (8), using $`N-1`$ for the number of measured helper qubits and writing $`\phi=\pi+\theta`$. The result here establishes its optimality over arbitrary separable success maps and rules out odd edge counts. [Garrett and Feder, *Cluster states from imperfect global entanglement*, New Journal of Physics 10, 033009 (2008)](https://doi.org/10.1088/1367-2630/10/3/033009)

## Uniform phases on the $`11`$ pattern

For $`\operatorname{diag}(1,1,1,u)`$, the transfer matrix is

```math
T_{11}(u)=\begin{pmatrix}1&1\\1&u\end{pmatrix}.
```

The coefficient of $`u^N`$ in $`P(u)`$ comes from the unique path of all ones and equals $`(\prod_j b_j)|1\rangle\langle1|`$. It is nonzero on any candidate Bell branch. For even $`N=2m>0`$ this contradicts the required form $`P(u)=(1-u)^m C`$, whose degree is $`m`$. Odd $`N`$ was already ruled out by the order of vanishing. Thus no nonzero exact success branch exists in this family on an open angular interval.

This restriction concerns the preparation with its angle-dependent single-site phases intact. Angle-dependent local rotations can change the resource. For example, the rotated helper basis of Frantzeskakis et al. explicitly depends on the controlled-phase weight in Eq. (5). The single-copy conclusion here assumes the apparatus has no access to that weight. [Frantzeskakis et al., *Extracting perfect GHZ states from imperfect weighted graph states via entanglement concentration*, Physical Review Research 5, 023124 (2023)](https://doi.org/10.1103/PhysRevResearch.5.023124)
