# One joint helper measurement

An odd-length wire with a common unknown angle has zero exact yield when every station acts separately. One calibrated Bell measurement on **adjacent** helpers changes the answer. For odd $`N\ge 3`$, it gives per-attempt success probability

```math
\binom{N-1}{(N-1)/2}\frac{|\sin(2\gamma)|^{N-1}}{2^{N-1}} .
```

The Bell measurement is a two-qubit operation during readout. All other helpers measure individually and both endpoints use only local Pauli corrections. The wire preparation and the Bell measurement have separate resource requirements.

## Pair records across a block

Let helpers $`u`$ and $`v`$ be distinct, with $`1\le u<v\le N-1`$. Set $`L=v-u`$ and $`M=N-L`$. Call bonds $`u+1,\ldots,v`$ the interior of the measured pair and call the other $`M`$ bonds exterior. The two measured helpers perform a Bell measurement in the $`X`$-label basis, using the four vectors

```math
\frac{|0,b\rangle_X+\sigma|1,1\oplus b\rangle_X}{\sqrt2},
\qquad b\in\{0,1\},\quad \sigma\in\{+1,-1\}.
```

The remaining helpers measure $`X`$. Together the records determine a pair $`h,h'`$ of helper label strings that differ precisely at $`u,v`$, along with their relative sign $`\sigma`$. For the representative edge string $`e`$ with $`e_1=0`$, use the recurrence $`e_{j+1}=e_j\oplus h_j`$. Replacing $`h`$ by $`h'`$ flips precisely the $`L`$ interior edge bits and leaves all exterior bits unchanged. In particular, it leaves $`e_N`$ unchanged. Write $`e'`$ for the resulting edge string.

Accept if $`e`$ has $`M/2`$ occupied exterior bonds. If all exterior bonds have the same angle $`\gamma_{\rm ext}`$, the exterior amplitudes of the two complementary strings agree on an accepted record. The interior amplitudes can be arbitrary. Denote those of $`e`$ and $`\bar e`$ by $`a`$ and $`a'`$, and denote the common exterior factor by $`w`$. The effect of replacing $`h`$ by $`h'`$ is to interchange $`a,a'`$. Up to an overall factor, the two endpoint coefficients after the Bell projection are therefore

```math
\frac{w}{\sqrt2}(a+\sigma a'),\qquad
\frac{w}{\sqrt2}(a'+\sigma a)=\sigma\frac{w}{\sqrt2}(a+\sigma a').
```

They multiply complementary endpoint labels, so every nonzero accepted outcome is an exact Bell state. The endpoint parity identifies the label correction and $`\sigma`$ identifies the phase correction. An angle estimate is unnecessary.

Both signs are accepted together or rejected together. Summing the probabilities over the two signs is equivalent to summing the probabilities of the corresponding separate $`X`$ strings. Thus the acceptance probability is the squared weight of all edge strings with balanced exterior occupations, with every interior occupation included. The latter sum is one, because $`\cos^2\gamma_j+\sin^2\gamma_j=1`$ on each interior bond. For even $`M`$, the exact yield of this protocol is

```math
P_{\rm pair}=\binom{M}{M/2}\frac{|\sin(2\gamma_{\rm ext})|^M}{2^M}.
```

If $`M`$ is odd, the balance criterion accepts no record. A zero-probability sign or helper outcome contributes nothing to the per-attempt yield.

## Adjacent and widely separated helpers

For adjacent helpers, $`L=1`$ and $`M=N-1`$. Each attempt uses one prepared wire, one nearest-neighbor Bell measurement, $`N-3`$ other single-qubit measurements and endpoint Pauli corrections. To implement the Bell measurement, apply a Hadamard to each helper, a CNOT from $`u`$ to $`v`$, and a Hadamard to $`u`$. The two $`Z`$ readouts give the sign bit at $`u`$ and parity $`b`$ at $`v`$. This gives the displayed positive yield for odd $`N`$ when the common angle is entangling, against the [zero separated-station yield](exact-local-yield.md) for the same source.

Taking $`u=1`$ and $`v=N-1`$ makes $`M=2`$, so the yield becomes $`|\sin(2\gamma_{\rm ext})|^2/2`$. Those two exterior bonds touch the endpoints. The yield is independent of the interior angles, including angles that leave individual interior bonds unentangled. In this case the Bell measurement acts on potentially distant helpers. Implementing it by teleporting one helper qubit requires one shared ebit and classical communication per attempt. A direct implementation can instead use quantum transmission or a joint gate coupling those helpers.

## Converse for an independently varying exterior angle

Suppose the exterior angle varies over an open interval independently of the interior angles. The two chosen helpers can act jointly and may communicate classically with the other stations. Every other station remains separate. Then $`P_{\rm pair}`$ is optimal for even $`M`$, and the exact yield is zero for odd $`M`$.

Fix the interior angles and represent the corrected success map by product Kraus operators across this grouping. A branch has a two-qubit bra on the helper pair, single-qubit bras on the other helpers, and separate endpoint operators. As in the [separated converse](exact-local-yield.md#converse-by-product-kraus-operators), strip the common exterior factor and write $`t=i\tan\gamma_{\rm ext}`$. In the endpoint transfer matrix, sum over the two labels of the joint bra. This replaces the entire transfer from helper $`u`$ through helper $`v`$ by a single two-by-two matrix $`Q`$. Its entries depend on the interior bond angles and the branch operators, independently of $`t`$. The exterior transfer factors remain in front of and behind $`Q`$, with one $`\operatorname{diag}(1,t)`$ for each of the $`M`$ exterior bonds.

The determinant of the endpoint coefficient matrix is therefore a constant times $`t^M`$, including the case where the constant is zero. The polynomial collinearity and determinant argument now applies at these fixed interior angles. It forces a nonzero successful branch to have even $`M`$ and only exterior degree $`M/2`$. An accepted branch thus acts only on the balanced-exterior component of the state. Orthogonality of the full edge configurations and completeness of the instrument give the stated upper bound. The Bell protocol attains it simultaneously at every exterior and interior angle.

When the same unknown angle also controls the interior bonds, $`Q`$ can depend on $`t`$. In that model the Bell protocol supplies an achievable yield.
