# Exact yield with separate stations

An attempt starts with one qubit at each of the sites $`0,\ldots,N`$ of an open chain, with $`N\ge 1`$. Each bond $`j`$ joins $`j-1`$ to $`j`$ and has a known domain label $`g(j)`$. Write $`N_g`$ for the number of bonds with label $`g`$. The source supplies

```math
|\Psi(\boldsymbol\gamma)\rangle
=\prod_{j=1}^N e^{i\gamma_{g(j)} Z_{j-1}Z_j}|+\rangle^{\otimes (N+1)} .
```

One angle $`\gamma_g`$ is shared exactly by all bonds in each domain. The vector $`\boldsymbol\gamma`$ can be any point of a specified nonempty open box, so there is no assumed relation between different domains. The stations know the labels and the box. They have local quantum operations, classical communication and local ancillas. Each station starts with one qubit of the supplied state and the stations have no preshared ancillary entanglement. The protocol uses a single copy and must be fixed across the box, including its success criterion and its record-dependent local corrections.

Success means that the two endpoint laboratories share one specified Bell pair after the prescribed corrections. An attempt includes all outcome branches, including failures of any filters. For these resources the optimum is

```math
P_{\rm local}(\boldsymbol\gamma)
=
\begin{cases}
\displaystyle \prod_g \binom{N_g}{N_g/2}\frac{|\sin(2\gamma_g)|^{N_g}}{2^{N_g}},
& \text{if every }N_g\text{ is even},\\[6pt]
0, & \text{if some }N_g\text{ is odd}.
\end{cases}
```

One protocol attains this probability at every angle in the box. The upper bound applies to separable success operations across the individual stations, so it includes adaptive local operations and classical communication.

## Edge occupations and local measurement records

Use $`|0\rangle_X=|+\rangle`$ and $`|1\rangle_X=|-\rangle`$. The two terms of a bond unitary are $`\cos\gamma\,I`$ and $`i\sin\gamma\,ZZ`$. In the expansion label the choice of the second term on bond $`j`$ by the bit $`e_j=1`$. For an edge string $`e`$, write $`k_g(e)=\sum_{j:g(j)=g}e_j`$ and

```math
\partial e=(e_1,e_1\oplus e_2,\ldots,e_{N-1}\oplus e_N,e_N).
```

The two incident bonds flip a site's $`X`$ label once for each occurrence of $`Z`$, giving the exclusive-or in $`\partial e`$. This map is injective on a path. One can reconstruct $`e_1`$ from the first site label and then each $`e_{j+1}`$ from $`e_j`$ and the label at site $`j`$. Thus the product states $`|\partial e\rangle_X`$ are orthonormal and the squared amplitude of each configuration is

```math
\prod_g (\cos^2\gamma_g)^{N_g-k_g(e)}(\sin^2\gamma_g)^{k_g(e)} .
```

Measure all $`N-1`$ helpers in $`X`$ and collect the bits $`h_j=e_j\oplus e_{j+1}`$. The record determines two possible edge strings, $`e`$ and its complement $`\bar e`$, by the above recurrence with either choice of $`e_1`$. Compute either one and accept exactly when $`k_g(e)=N_g/2`$ for every domain. The two strings then have equal **complex** amplitudes for every angle and complementary endpoint labels. Their normalized sum is $`(|00\rangle_X+|11\rangle_X)/\sqrt 2`$ or $`(|01\rangle_X+|10\rangle_X)/\sqrt 2`$. The helper parity $`\bigoplus_j h_j=e_1\oplus e_N`$ identifies which correction to apply. A physical $`Z`$ at one endpoint flips its $`X`$ label, so a single conditional Pauli suffices.

Every balanced edge configuration belongs to one accepted record. Summing their squared amplitudes gives the stated product of binomial weights. Each attempt uses one prepared chain, one measurement per helper, and at most one endpoint Pauli. The acceptance rule and correction use neither an angle estimate nor a filter. For a single domain and even $`N`$, Stirling's formula gives

```math
P_{\rm local}(\gamma)
\sim\sqrt{\frac{2}{\pi N}}\,|\sin(2\gamma)|^N
```

at a fixed angle with nonzero sine. In particular, the optimal fixed-control yield at the ideal Ising angle $`\gamma=\pi/4`$ still scales as $`N^{-1/2}`$ when the same operation must be exact on an open box containing that angle.

## Converse by product Kraus operators

Include the endpoint corrections in the success map and discard all outputs except the pair. A separable success map has a representation by product Kraus operators

```math
K_\ell=A_\ell\otimes b_{\ell,1}\otimes\cdots\otimes b_{\ell,N-1}\otimes B_\ell,\qquad
\sum_\ell K_\ell^\dagger K_\ell\le I .
```

Each $`b_{\ell,j}`$ is a bra because the helper's local quantum output has been discarded. Each endpoint operator maps its input qubit to its output qubit. A protocol that interacts with a station more than once is covered because the composed operator along an outcome path is a product across stations. Refining local Kraus labels or tracing out local outputs preserves the product representation.

The output of the success map, whenever it occurs, is proportional to the projector onto the specified Bell state. Positivity implies that every $`K_\ell|\Psi(\boldsymbol\gamma)\rangle`$ is either zero or collinear with that Bell vector. A leaf that can be nonzero on an allowed input must have invertible $`A_\ell`$ and $`B_\ell`$, since a rank-one operator on an endpoint can produce only a vector of Schmidt rank at most one.

For the following polynomial argument, take an open subbox on which the cosines are nonzero. Put $`t_g=i\tan\gamma_g`$ and strip the common scalar $`C(\boldsymbol\gamma)=\prod_g(\cos\gamma_g)^{N_g}`$ from the state. In the $`X`$ basis its expansion is

```math
C(\boldsymbol\gamma)^{-1}|\Psi(\boldsymbol\gamma)\rangle
=\sum_e \left(\prod_g t_g^{k_g(e)}\right)|\partial e\rangle_X.
```

Fix one leaf and omit its label. The matrix of endpoint coefficients is

```math
M(\mathbf t)
=A D_{g(1)} U_1 D_{g(2)} \cdots U_{N-1}D_{g(N)} B^{\mathsf T},
\qquad
D_g=\operatorname{diag}(1,t_g),
```

where the auxiliary indices of the product are the successive edge bits. If $`b_j(x)=b_j|x\rangle_X`$, then $`(U_j)_{s,s'}=b_j(s\oplus s')`$. This product follows directly by summing the expansion over the internal edge bits with the two endpoint bits fixed.

Every entry of $`M`$ is a polynomial. Collinearity with the fixed Bell coefficient matrix $`T`$ on the open subbox gives the polynomial identity $`M(\mathbf t)=f(\mathbf t)T`$. To see this, take a nonzero entry of $`T`$ to define the polynomial $`f`$. Every remaining entry minus the corresponding entry of $`fT`$ vanishes on a product of intervals in $`i\mathbb R`$ and hence is the zero polynomial. The determinant now yields

```math
f(\mathbf t)^2\det T
=\det M(\mathbf t)
=\left(\det A\,\det B\,\prod_{j=1}^{N-1}\det U_j\right)\prod_g t_g^{N_g}.
```

The Bell matrix $`T`$ has full rank. If the angle-independent prefactor vanishes, then $`f=0`$ and the leaf never succeeds. Otherwise the square of a nonzero polynomial is a nonzero monomial. Unique factorization of complex polynomials forces $`N_g`$ even for every $`g`$ and

```math
f(\mathbf t)=c_\ell\prod_g t_g^{N_g/2}.
```

This establishes the odd-domain obstruction. It also shows that every success leaf annihilates the stripped state's coefficient vector at each other occupation degree. Let $`\Pi_{\rm bal}`$ project onto the span of the edge configurations with all domains balanced. Each coefficient vector is the sum of precisely the configurations with its degree, so $`K_\ell|\Psi\rangle=K_\ell\Pi_{\rm bal}|\Psi\rangle`$. The equality extends to angles at which a cosine vanishes by continuity. The trace bound on the success map then gives

```math
P_{\rm success}
=\sum_\ell \|K_\ell\Pi_{\rm bal}|\Psi\rangle\|^2
\le \|\Pi_{\rm bal}|\Psi\rangle\|^2 .
```

This last norm is the probability of balanced independent bond bits before the incidence map. It equals the probability attained by the $`X`$ protocol.

## The common-angle predecessor

Garrett and Feder gave the common-phase $`X`$ protocol and the same central-binomial success probability in Section 2.3 and equation (8) of *Cluster states from imperfect global entanglement*. Their oriented gate $`CSX_\phi=\operatorname{diag}(1,1,e^{i\phi},1)`$ on every bond is equivalent along an open path to the Ising source at $`\gamma=-\phi/4`$ up to a global phase and the boundary rotation $`e^{i\phi(Z_N-Z_0)/4}`$. For the source initialized to $`|+\rangle`$ at both ends, this rotation fixes the two accepted plus Bell states in the $`X`$ basis. Taking their $`\phi=\pi+\theta`$ gives $`|\sin(2\gamma)|=|\cos(\theta/2)|`$ in their formula. The converse above supplies optimality against arbitrary separable success operations and establishes the law for multiple independent calibration domains. [Garrett and Feder, New Journal of Physics **10**, 033009 (2008)](https://doi.org/10.1088/1367-2630/10/3/033009)

See [one joint helper measurement](joint-helper.md) for a protocol with a different measurement resource.
