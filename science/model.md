# The calibration promise

Alice and Bob hold sites $`0`$ and $`N`$ of an open chain. The $`N-1`$ helpers each hold one qubit at an intermediate site. The source supplies one freshly prepared chain per attempt. It starts with all sites in $`|+\rangle`$ and applies one Ising gate on each of the $`N`$ bonds. Let $`g(j)`$ label the calibration group of bond $`j`$. The supplied state is

```math
|\psi(\boldsymbol{\gamma})\rangle =
\left(\prod_{j=1}^{N} e^{i\gamma_{g(j)} Z_{j-1}Z_j}\right)|+\rangle^{\otimes(N+1)}.
```

The group assignment is known. The same angle applies to all bonds in a group, and the actual angles form an unknown point in a product of prescribed nonempty open intervals in $`(0,\pi/2)`$. The intervals can be arbitrarily narrow. Groups can interleave. The measurements, conditional corrections, filters, and acceptance rule may use the promise and the reported outcomes.

## Local operations and exact success

A laboratory may use a local ancilla, arbitrary measurements, and classical feedforward. No quantum systems travel between laboratories and no additional shared entanglement is supplied. The exact success flag certifies the same known Bell pair on two designated output qubits, including after discarding all other registers. We include any record-dependent local corrections in the success operation. In the analytic converse, this operation can be any fully separable trace-nonincreasing completely positive map, a larger class than LOCC.

The probability is unconditional per supplied chain. Rejected outcomes and failed local filters each consume the chain. A guarantee means exact conditional output throughout the promised angle region, with pointwise success probability allowed to vary. At an angle where the measured success probability is zero, the exact-output equation still holds.

For the special joint-helper comparison, two specified helpers instead act as one laboratory. The required two-qubit Bell measurement is a charged quantum operation across the original sites. For the finite-infidelity comparison, the target is the same fixed Bell pair and the stated fidelity refers to the accepted state after feedforward.

## Endpoints, signs, and angles

We label $`|+\rangle`$ and $`|-\rangle`$ by bits $`0`$ and $`1`$ in the physical $`X`$ basis. The bit flip in this basis is the physical Pauli $`Z`$. This convention makes the outcome-dependent endpoint correction explicit.

The source gates above are Ising gates in the laboratory basis. Replacing each with a controlled-phase gate changes the source by angle-dependent one-qubit rotations. Their distribution across the wire depends on the orientation of those gates, as the [controlled-phase comparison](controlled-phase.md) shows. This distinction remains operational when the angle is inaccessible.
