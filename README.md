# Calibration-Free Entanglement Wire

**How often can an uncalibrated quantum wire deliver a perfect Bell pair?** On a single open Ising chain, each independently drifting group of bonds must contain an even number of bonds. If any group is odd, even adaptive local operations and classical communication give zero exact yield. If every group is even, single-qubit $`X`$ measurements reach the optimum.

For $`N`$ bonds with one unknown angle $`\gamma`$, the optimal probability per supplied chain is

```math
p_{\mathrm{local}}(\gamma)=
\begin{cases}
\binom{N}{N/2}\,|\sin(2\gamma)|^N/2^N, & N\text{ even},\\
0, & N\text{ odd}.
\end{cases}
```

The $`X`$ outcomes identify two complementary bond configurations. Accept when both select half the bonds in each calibration group, then apply the endpoint Pauli correction indicated by the record. This uses one qubit per site, one readout per helper, and classical communication. Garrett and Feder obtained the even-chain probability for their oriented controlled-phase wire. The [converse](science/exact-local-yield.md) establishes that the probability is optimal over all separable success operations and gives the product law for independent groups. [Garrett and Feder, New Journal of Physics 10, 033009 (2008)](https://doi.org/10.1088/1367-2630/10/3/033009)

A single joint Bell measurement on neighboring helpers gives positive exact yield on an odd uniform chain. It changes which bond configurations remain coherent and costs a two-qubit operation across the helper sites. The [joint-helper account](science/joint-helper.md) gives its success probability and the corresponding result for more widely separated helpers.

## Hidden calibration pairs

If equal-angle bonds are paired secretly, a common exact protocol has positive generic yield precisely when all possible pairings together form a bipartite graph. For N bonds, about N/2 bits of matching advice suffice and are necessary to leading order. [Hidden calibration pairs](science/hidden-pairings.md)

## Read the science

| Question | Account |
|---|---|
| What does the apparatus know, and what counts as success? | [Calibration promise and resources](science/model.md) |
| Why is the balanced-sector probability optimal? | [Exact local yield](science/exact-local-yield.md) |
| How can a joint measurement make an odd chain work? | [Joint-helper measurements](science/joint-helper.md) |
| How does gate orientation change what can be heralded? | [Controlled-phase wires](science/controlled-phase.md) |
| How much can the success probability increase when accepted infidelity is allowed? | [Finite-infidelity bounds](science/finite-infidelity.md) |

The [science map](science/README.md) connects the results. The [related-work account](references/RELATED_WORK.md) gives the comparison with stochastic cluster-state preparation, entanglement localization, and universal concentration.

## Learn and reproduce

Use the [Watrous bridge](learning/WATROUS_BRIDGE.md) and [30 milestones](learning/MILESTONES.md) for self-directed study. The [reading guide](llms.txt) maps specific scientific questions to the relevant files.

With Python 3 and NumPy installed, run:

```bash
python3 code/verify_wire.py
python3 verification/check_hidden_pairings.py
```

The [verification guide](verification/README.md) explains which finite instances are checked and which guarantees follow from the proofs.

## Scope

Each attempt supplies one pure chain with a known layout and unknown angles in prescribed open intervals. The sites use angle-independent measurement and feedforward. Every attempt consumes the full chain, including rejected records. The claimed rates concern this single-copy setting. The [joint measurement](science/joint-helper.md) and [finite-infidelity bounds](science/finite-infidelity.md) give separate benchmarks under their stated resources.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
