# From Watrous to an uncalibrated entanglement wire

A chain of qubits has already interacted through neighboring Ising couplings. Each site can perform local measurements and exchange classical messages. Two endpoints want to keep an exact Bell pair, even though the coupling angles are unknown. The protocol has to identify success from the measurement record alone.

The educational anchor is **John Watrous, *The Theory of Quantum Information***, Cambridge University Press, 2018. The section numbers below follow the author's manuscript of Chapter 6, checked against the published chapter. [Author's chapter PDF](https://jhwatrous.github.io/TQI.6.pdf) · [Publisher chapter](https://doi.org/10.1017/9781316848142.007)

## Targeted reading

| Watrous | Idea to carry into the wire | Project route |
|---|---|---|
| [§6.1.1](https://jhwatrous.github.io/TQI.6.pdf#page=1), separability and entanglement rank | The partition into laboratories determines which product operators are available. The matrix of amplitudes across a cut determines the Schmidt rank of a pure state. | [Physical model](../science/model.md), [M01–M07](MILESTONES.md#m01-the-supplied-chain) |
| [§6.1.2](https://jhwatrous.github.io/TQI.6.pdf#page=15), especially Propositions 6.18 and 6.26 | Separable completely positive maps have product Kraus operators. LOCC sits inside the separable class. | [Exact local yield](../science/exact-local-yield.md), [M08–M10](MILESTONES.md#m08-the-success-instrument) |
| [§6.1.3](https://jhwatrous.github.io/TQI.6.pdf#page=23), separable and LOCC measurements | Outcome labels can be communicated as classical data. A joint measurement changes the allowed partition and the physical resources. | [Joint-helper measurements](../science/joint-helper.md), [M25–M26](MILESTONES.md#m25-a-neighboring-bell-measurement) |
| [§6.2.1](https://jhwatrous.github.io/TQI.6.pdf#page=30), entanglement transformation | For a specified pure state on two parties, pure-state conversion depends on the reduced-state spectra. | [Fixed versus calibrated control](MILESTONES.md#m22-the-calibrated-comparison) |

## Translate the textbook objects into the wire

| Textbook object | In the wire |
|---|---|
| A bipartition $`\mathcal X:\mathcal Y`$ | A single-site laboratory partition for operations, and a two-endpoint split for the target state. |
| A vectorized matrix $`\operatorname{vec}(A)`$ | Write the endpoint vector explicitly as $`\sum_{x,y} M_{xy}\lvert x_X\rangle\lvert y_X\rangle`$, with left labels indexing rows of $`M`$. The singular values are the unnormalized Schmidt coefficients. |
| A separable map $`\Xi`$ | The accepted operation on one full chain. It includes the endpoint corrections and may decrease the trace. |
| Product Kraus operators $`A_a\otimes B_a`$ | One endpoint operator per end and one scalar bra per helper in a refined branch. The extensions from two factors to many follow by expanding the Kraus sums of the local completely positive maps. |

The probability of a refined outcome is the squared norm of its endpoint vector. Its unnormalized left reduction is $`MM^{\dagger}`$. A nonzero matrix representing the prescribed Bell pair is proportional to its fixed invertible coefficient matrix. In particular, multiplying by a rank-one endpoint filter cannot help create this output.

Combine the corrected accepted outcomes into one map. Its output must be a nonnegative scalar times the Bell projector at every allowed angle. If a vector orthogonal to the Bell state had a nonzero overlap with any refined output, it would have a strictly positive expectation in the sum of output projectors. Exact purity therefore constrains every nonzero refined branch, even when the public success flag hides the underlying record.

Watrous's pure-state transformation framework helps explain the endpoint target and the importance of knowing the input. The wire proof has an additional quantifier. A single instrument must deliver the target for all angles in the promised open domain. Its chain-wide transfer determinant is a polynomial in the unknown angle variables. This is the step that links the exact output to a balanced sector and forces the odd-group obstruction. [Proof of the optimal yield](../science/exact-local-yield.md)

## Work through two bonds

Take three sites with two equal unknown angles $`\gamma`$. In the $`X`$ basis use $`\lvert 0_X\rangle=\lvert +\rangle`$ and $`\lvert 1_X\rangle=\lvert -\rangle`$. Expand each Ising gate as

```math
e^{i\gamma Z\otimes Z}=\cos\gamma\,I+i\sin\gamma\,Z\otimes Z.
```

Selecting the $`Z\otimes Z`$ term on a bond toggles both adjacent $`X`$-basis labels. For bond-selection bits $`e_1,e_2`$, the three output labels are $`(e_1,e_1\oplus e_2,e_2)`$. When the middle site measures the label 1, the two compatible selections are $`01`$ and $`10`$. Their coefficients are both $`i\sin\gamma\cos\gamma`$.

The conditional endpoint state is therefore proportional to $`\lvert 0_X1_X\rangle+\lvert 1_X0_X\rangle`$. Applying $`Z`$ to the right endpoint gives the designated Bell state. This branch occurs with probability $`2\sin^2\gamma\cos^2\gamma`$ on a fresh chain. The label 0 leaves selections $`00`$ and $`11`$, whose relative magnitudes vary with the angle. The fixed protocol charges that branch as a consumed attempt.

For a longer path, the helper labels give all successive differences between neighboring bond bits. These differences leave exactly two choices, one selection and its complement. When their occupation counts balance within every independently drifting group, both choices have the same angle-dependent scalar. The exact converse shows that accepting these records retains the full available probability under local operations. [Exact local yield](../science/exact-local-yield.md)

## Checks to carry into the proofs

- Calculate the endpoint reduction for the accepted two-bond branch. Its two eigenvalues agree before normalization.
- Trace a four-bond example whose groups alternate. Check balance within each known group, even when a group occupies disconnected bonds.
- Compare neighboring-helper joint readout with separate single-site readout. The Bell measurement coherently combines helper strings and uses a joint quantum operation. [Joint-helper measurements](../science/joint-helper.md)
- Follow the controlled-phase comparison through its endpoint rotations. The ordinary and oriented controlled-phase gates produce different robust guarantees under the available controls. [Controlled-phase chains](../science/controlled-phase.md)
- Run the [finite verifier](../code/verify_wire.py) to compare small-chain probabilities and endpoint states. The polynomial argument carries the converse beyond the checked sizes.

Continue with the [30-milestone map](MILESTONES.md) or read the [physical model](../science/model.md) and [exact proof](../science/exact-local-yield.md) directly.
