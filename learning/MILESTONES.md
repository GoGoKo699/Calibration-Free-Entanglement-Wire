# Project understanding map

These 30 milestones follow the scientific story of the calibration-free entanglement wire. The 12 background milestones build the model from local qubits, bond amplitudes and site-local operations. The 18 narrative milestones reconstruct the exact proof and measurement, then examine how it changes with a different gate, joint access or relaxed fidelity.

Use the [Watrous bridge](WATROUS_BRIDGE.md) for prerequisite reading and the two-bond worked example. The [model](../science/model.md) and proof pages own the precise statements. The milestones give common understanding targets and a reading order.

| Phase | Milestones | Progression |
|---|---|---|
| Background and preliminaries | [M01](#m01-the-supplied-chain)–[M06](#m06-a-matrix-for-two-endpoints) | From local sites and bond amplitudes to a matrix for endpoint states |
| Background and preliminaries | [M07](#m07-a-designated-bell-pair)–[M12](#m12-the-complete-wire-question) | From Bell success and locality to a complete open-parameter problem |
| Narrative and innovation | [M13](#m13-the-endpoint-transfer-matrix)–[M17](#m17-the-probability-upper-bound) | From branch determinants to the balanced-sector upper bound |
| Narrative and innovation | [M18](#m18-what-the-local-readouts-reveal)–[M21](#m21-the-sharp-local-law) | From local records to the protocol that attains the bound |
| Narrative and innovation | [M22](#m22-the-calibrated-comparison)–[M26](#m26-the-cost-and-reach-of-joint-readout) | From calibrated and controlled-phase comparisons to joint-helper access |
| Narrative and innovation | [M27](#m27-a-controlled-fidelity-relaxation)–[M30](#m30-the-complete-scientific-story) | From finite infidelity and checks to the combined scientific account |

## Phase I — background and preliminaries

### M01 The supplied chain

**Central question.** What enters one attempt, and what may each laboratory do?

**Understanding target.** Identify the two endpoint qubits, the helper sites and the preparation gates. Explain why a local laboratory can exchange a classical result while its quantum system remains at the site.

**Prerequisites.** None within this map.

**Conceptual connection.** The site partition distinguishes local measurements from a joint operation across sites.

**Canonical sources.** [Physical model](../science/model.md)

### M02 Two bases for the same qubit

**Central question.** Which basis makes the effect of Pauli $`Z`$ easy to follow?

**Understanding target.** Describe the computational and $`X`$ bases and track how $`Z`$ switches the two $`X`$-basis labels.

**Prerequisites.** [M01](#m01-the-supplied-chain).

**Conceptual connection.** This basis choice converts the effect of a bond term into an update of two local labels.

**Canonical sources.** [Physical model](../science/model.md)

### M03 A coherent choice on one bond

**Central question.** How does one Ising gate generate two terms?

**Understanding target.** Expand the gate into identity and $`Z\otimes Z`$ terms and interpret the cosine and sine as amplitudes. Explain why measuring before the two terms interfere would change the quantum state.

**Prerequisites.** [M02](#m02-two-bases-for-the-same-qubit).

**Conceptual connection.** The same two amplitudes are attached to every occurrence of an angle group.

**Canonical sources.** [Physical model](../science/model.md)

### M04 Bond selections and site labels

**Central question.** How does an entire bond selection become an $`X`$-basis string?

**Understanding target.** Take the parity of selected bonds incident on a site. Reconstruct every bond bit successively from the left endpoint and the site labels.

**Prerequisites.** [M02](#m02-two-bases-for-the-same-qubit), [M03](#m03-a-coherent-choice-on-one-bond).

**Conceptual connection.** Injectivity on an open path makes different bond selections orthogonal and later permits exact probability accounting.

**Canonical sources.** [Physical model](../science/model.md) · [Exact local yield](../science/exact-local-yield.md)

### M05 Norm and event probability

**Central question.** When can squared amplitudes be added?

**Understanding target.** Use an orthogonal projection to compute a set of $`X`$-basis probabilities. Distinguish orthogonal selections in the full state from alternatives that can arrive at the same endpoint state after helpers are measured.

**Prerequisites.** [M03](#m03-a-coherent-choice-on-one-bond), [M04](#m04-bond-selections-and-site-labels).

**Conceptual connection.** Balanced-sector weight is a norm in the full input. It need not be the probability of any one helper string.

**Canonical sources.** [Exact local yield](../science/exact-local-yield.md) · [Watrous bridge](WATROUS_BRIDGE.md)

### M06 A matrix for two endpoints

**Central question.** How does a coefficient matrix represent endpoint entanglement?

**Understanding target.** Put the left endpoint label in the row and the right endpoint label in the column. Read the unnormalized subsystem reduction and Schmidt rank from this matrix.

**Prerequisites.** [M02](#m02-two-bases-for-the-same-qubit), [M05](#m05-norm-and-event-probability).

**Conceptual connection.** A rank-two Bell state requires an invertible coefficient matrix, which makes the branch determinant informative.

**Canonical sources.** [Watrous bridge](WATROUS_BRIDGE.md) · [Watrous, Chapter 6](https://jhwatrous.github.io/TQI.6.pdf)

### M07 A designated Bell pair

**Central question.** What exactly is promised when the success bit is set?

**Understanding target.** Identify the fixed maximally entangled two-qubit target. Explain how a local Pauli selected from a classical record can put different successful outcomes in that target state.

**Prerequisites.** [M01](#m01-the-supplied-chain), [M06](#m06-a-matrix-for-two-endpoints).

**Conceptual connection.** The final endpoint matrix has one fixed direction after the prescribed corrections.

**Canonical sources.** [Physical model](../science/model.md) · [Watrous bridge](WATROUS_BRIDGE.md)

### M08 The success instrument

**Central question.** How are acceptance and correctness expressed in the same map?

**Understanding target.** Read a completely positive success map as an unnormalized output. Its trace gives yield per supplied chain, and its direction gives the corrected conditional state when the trace is positive.

**Prerequisites.** [M05](#m05-norm-and-event-probability), [M07](#m07-a-designated-bell-pair).

**Conceptual connection.** Exact conditional output gives a linear operator identity for the success ensemble, with zero success at a point allowed.

**Canonical sources.** [Physical model](../science/model.md) · [Watrous bridge](WATROUS_BRIDGE.md)

### M09 Adaptive local operations

**Central question.** Why is a fixed transcript described by a product operator?

**Understanding target.** Follow the operations at each site along one transcript and multiply the local maps in order. Recognize that each later operation may depend on earlier classical outcomes.

**Prerequisites.** [M01](#m01-the-supplied-chain), [M08](#m08-the-success-instrument).

**Conceptual connection.** Adaptation changes which product is selected, while each refined operator still factors across laboratories.

**Canonical sources.** [Physical model](../science/model.md) · [Watrous, Chapter 6](https://jhwatrous.github.io/TQI.6.pdf)

### M10 Separable-map converse

**Central question.** Why can the proof analyze fully separable maps?

**Understanding target.** Relate local operations and classical communication to product Kraus decompositions. Explain why an upper bound for the larger separable class applies to all allowed protocols.

**Prerequisites.** [M08](#m08-the-success-instrument), [M09](#m09-adaptive-local-operations).

**Conceptual connection.** A local protocol can attain a bound proved over a larger class, yielding the same optimum in both classes.

**Canonical sources.** [Exact local yield](../science/exact-local-yield.md) · [Watrous, Chapter 6](https://jhwatrous.github.io/TQI.6.pdf)

### M11 One identity across an open interval

**Central question.** What can a continuum of unknown angles force that one calibrated angle cannot?

**Understanding target.** Use the fact that equality of polynomials on a real open interval fixes all coefficients. Extend this reasoning one variable at a time to independent angle groups.

**Prerequisites.** [M03](#m03-a-coherent-choice-on-one-bond), [M06](#m06-a-matrix-for-two-endpoints).

**Conceptual connection.** Exact success on an open product domain constrains the entire polynomial of each successful leaf.

**Canonical sources.** [Exact local yield](../science/exact-local-yield.md)

### M12 The complete wire question

**Central question.** Which assumptions enter the optimization together?

**Understanding target.** State the one-chain resource, known groups, unknown angles allowed to vary independently, fixed site-local strategy, and designated exact output. Count a rejected chain as an attempt.

**Prerequisites.** [M01](#m01-the-supplied-chain), [M07](#m07-a-designated-bell-pair), [M08](#m08-the-success-instrument), [M10](#m10-separable-map-converse), [M11](#m11-one-identity-across-an-open-interval).

**Conceptual connection.** This complete model distinguishes the project from calibrated state conversion and repeated-copy concentration.

**Canonical sources.** [Physical model](../science/model.md) · [Watrous bridge](WATROUS_BRIDGE.md)

## Phase II — narrative and innovation

### M13 The endpoint transfer matrix

**Central question.** How do local helper bras contract the whole chain?

**Understanding target.** Follow a chosen bond-label path and read its contribution from a product of diagonal bond factors and two-by-two helper factors. Identify the meaning of a diagonal and an off-diagonal helper entry.

**Prerequisites.** [M04](#m04-bond-selections-and-site-labels), [M06](#m06-a-matrix-for-two-endpoints), [M09](#m09-adaptive-local-operations), [M12](#m12-the-complete-wire-question).

**Conceptual connection.** Matrix multiplication sums exactly the coherent histories compatible with a refined helper outcome.

**Canonical sources.** [Exact local yield](../science/exact-local-yield.md)

### M14 The determinant of a branch

**Central question.** Why does each edge contribute one power of its phase variable?

**Understanding target.** Use determinant multiplicativity to isolate the phase powers from the fixed endpoint and helper factors. Separate branches that vanish identically from nonzero branches that can output a Bell pair.

**Prerequisites.** [M07](#m07-a-designated-bell-pair), [M11](#m11-one-identity-across-an-open-interval), [M13](#m13-the-endpoint-transfer-matrix).

**Conceptual connection.** The graph's group sizes appear as multiplicities of the phase variables in a single monomial.

**Canonical sources.** [Exact local yield](../science/exact-local-yield.md)

### M15 The even-group obstruction

**Central question.** Why can an odd group rule out every exact success branch?

**Understanding target.** Combine Bell collinearity with the monomial determinant to see that the determinant is a constant times the square of a polynomial. Compare its powers with the group sizes.

**Prerequisites.** [M08](#m08-the-success-instrument), [M11](#m11-one-identity-across-an-open-interval), [M14](#m14-the-determinant-of-a-branch).

**Conceptual connection.** The obstruction comes from calibrations that vary independently, so even total length can still be insufficient.

**Canonical sources.** [Exact local yield](../science/exact-local-yield.md)

### M16 The balanced input sector

**Central question.** Why must successful branches use only balanced bond counts?

**Understanding target.** Identify the one allowed power in each angle variable and match it to the total number of selected bonds from that group. Project the input onto the configurations with those counts.

**Prerequisites.** [M04](#m04-bond-selections-and-site-labels), [M11](#m11-one-identity-across-an-open-interval), [M15](#m15-the-even-group-obstruction).

**Conceptual connection.** The algebraic restriction on the endpoint output identifies a concrete orthogonal sector in the input.

**Canonical sources.** [Exact local yield](../science/exact-local-yield.md)

### M17 The probability upper bound

**Central question.** How do branch statements bound the yield of an arbitrary adaptive protocol?

**Understanding target.** Replace the original input by its balanced component inside every successful branch. Apply Kraus completeness to bound the sum of the resulting squared norms.

**Prerequisites.** [M05](#m05-norm-and-event-probability), [M08](#m08-the-success-instrument), [M10](#m10-separable-map-converse), [M16](#m16-the-balanced-input-sector).

**Conceptual connection.** This step combines the restriction on each branch with a single total probability allowance.

**Canonical sources.** [Exact local yield](../science/exact-local-yield.md)

### M18 What the local readouts reveal

**Central question.** Why does a complete helper $`X`$ record leave two possible bond selections?

**Understanding target.** Use the helper labels as successive differences of the bond bits. Start the recursion with either first bit and show that the two inferred strings complement one another.

**Prerequisites.** [M02](#m02-two-bases-for-the-same-qubit), [M04](#m04-bond-selections-and-site-labels), [M13](#m13-the-endpoint-transfer-matrix).

**Conceptual connection.** The laboratory record identifies a pair of coherent histories while preserving their endpoint superposition.

**Canonical sources.** [Exact local yield](../science/exact-local-yield.md) · [Watrous bridge](WATROUS_BRIDGE.md)

### M19 Acceptance and endpoint correction

**Central question.** When does the record certify an exact Bell pair?

**Understanding target.** Check whether both complementary histories select half the bonds in every group. Compare the two amplitudes and use the endpoint labels to select a known local Pauli.

**Prerequisites.** [M07](#m07-a-designated-bell-pair), [M16](#m16-the-balanced-input-sector), [M18](#m18-what-the-local-readouts-reveal).

**Conceptual connection.** The acceptance criterion is computable from the outcome record and known group assignments without knowing the angles.

**Canonical sources.** [Exact local yield](../science/exact-local-yield.md) · [Watrous bridge](WATROUS_BRIDGE.md)

### M20 The product of binomial weights

**Central question.** How does the probability of balanced records factor?

**Understanding target.** Count the choices of half the bonds within each group and multiply their common squared amplitude by the counts. Explain why noncontiguous bonds may share one angle group.

**Prerequisites.** [M05](#m05-norm-and-event-probability), [M16](#m16-the-balanced-input-sector), [M19](#m19-acceptance-and-endpoint-correction).

**Conceptual connection.** The probability factorization comes from disjoint bond counts in the expansion, regardless of spatial ordering.

**Canonical sources.** [Exact local yield](../science/exact-local-yield.md)

### M21 The sharp local law

**Central question.** What does the attained bound say at finite length and near the ideal angle?

**Understanding target.** Combine the obstruction, the norm bound and the matching measurement. Explain why one common angle gives a binomial suppression at the ideal cluster angle and why separately drifting singleton groups give zero exact yield.

**Prerequisites.** [M15](#m15-the-even-group-obstruction), [M17](#m17-the-probability-upper-bound), [M19](#m19-acceptance-and-endpoint-correction), [M20](#m20-the-product-of-binomial-weights).

**Conceptual connection.** This is the one-attempt optimum over all allowed local protocols and exhibits a dependence on the correlation of calibration drift.

**Canonical sources.** [Exact local yield](../science/exact-local-yield.md)

### M22 The calibrated comparison

**Central question.** How does knowing the actual phase change the wire task?

**Understanding target.** Relate the branch Schmidt coefficients to an angle-dependent endpoint filter. Distinguish the previously known common-phase constructive protocol from the converse and group extension proved here.

**Prerequisites.** [M07](#m07-a-designated-bell-pair), [M12](#m12-the-complete-wire-question), [M19](#m19-acceptance-and-endpoint-correction), [M21](#m21-the-sharp-local-law).

**Conceptual connection.** A strategy calibrated to one angle has a different guarantee from a single fixed protocol required to work throughout an interval.

**Canonical sources.** [Controlled-phase chains](../science/controlled-phase.md) · [Exact local yield](../science/exact-local-yield.md) · [Watrous, Chapter 6](https://jhwatrous.github.io/TQI.6.pdf)

### M23 Same-sign controlled phases

**Central question.** Why can an ordinary controlled-phase chain lose exact robust yield at every length?

**Understanding target.** Track the computational-basis transfer factor and its top-degree history. Explain why a nonzero highest-degree term cannot belong to the lower-degree scalar multiple required by Bell success.

**Prerequisites.** [M11](#m11-one-identity-across-an-open-interval), [M13](#m13-the-endpoint-transfer-matrix), [M14](#m14-the-determinant-of-a-branch), [M15](#m15-the-even-group-obstruction).

**Conceptual connection.** Locally equivalent gate descriptions at a known angle can require different physical controls when that angle is unknown.

**Canonical sources.** [Controlled-phase chains](../science/controlled-phase.md)

### M24 The oriented controlled-phase wire

**Central question.** How does orientation change the controlled-phase comparison?

**Understanding target.** Relate the oriented gate to the Ising preparation through its opposite endpoint rotations. Explain why those rotations cancel on every possible exact successful branch of the oriented chain.

**Prerequisites.** [M14](#m14-the-determinant-of-a-branch), [M15](#m15-the-even-group-obstruction), [M22](#m22-the-calibrated-comparison), [M23](#m23-same-sign-controlled-phases).

**Conceptual connection.** This identifies the exact model in which the earlier Garrett–Feder yield and the new converse agree.

**Canonical sources.** [Controlled-phase chains](../science/controlled-phase.md)

### M25 A neighboring Bell measurement

**Central question.** How can two neighboring helpers activate odd-length delivery?

**Understanding target.** Track the pair of $`X`$-basis strings combined by one Bell-basis projection. Explain why the paired bond lists differ on the shared bond and why balancing the other bonds ensures the endpoint amplitudes match up to a known sign.

**Prerequisites.** [M18](#m18-what-the-local-readouts-reveal), [M19](#m19-acceptance-and-endpoint-correction), [M21](#m21-the-sharp-local-law).

**Conceptual connection.** The new branch is a coherent combination of records, a resource available after admitting one joint quantum operation.

**Canonical sources.** [Joint-helper measurements](../science/joint-helper.md)

### M26 The cost and reach of joint readout

**Central question.** What changes when the joint measurement spans distant helpers?

**Understanding target.** Separate the exterior bonds that must balance from the intervening bonds toggled by the pairing. Account for the joint operation and identify when a witness yield gives an achievable rate.

**Prerequisites.** [M12](#m12-the-complete-wire-question), [M20](#m20-the-product-of-binomial-weights), [M25](#m25-a-neighboring-bell-measurement).

**Conceptual connection.** A distance-independent success benchmark with remote joint access is a different physical interface from the separated-wire optimum.

**Canonical sources.** [Joint-helper measurements](../science/joint-helper.md)

### M27 A controlled fidelity relaxation

**Central question.** How do nearly balanced records determine approximate quality?

**Understanding target.** Compare the relative endpoint amplitudes on a record that misses the balance criterion. Use a known calibration window to decide which imbalance values can meet a fixed fidelity threshold uniformly.

**Prerequisites.** [M11](#m11-one-identity-across-an-open-interval), [M18](#m18-what-the-local-readouts-reveal), [M19](#m19-acceptance-and-endpoint-correction), [M21](#m21-the-sharp-local-law).

**Conceptual connection.** The exact parity obstruction and a near-Bell acceptance rule answer different questions about the same chain.

**Canonical sources.** [Finite infidelity](../science/finite-infidelity.md)

### M28 A yield and fidelity bound

**Central question.** How do local entanglement constraints limit approximate attempts?

**Understanding target.** Distinguish the Bell fidelity of one accepted chain from total success-weighted fidelity. Relate the determinant bound to the deterministic or heralded comparison in the finite-infidelity account.

**Prerequisites.** [M08](#m08-the-success-instrument), [M14](#m14-the-determinant-of-a-branch), [M17](#m17-the-probability-upper-bound), [M27](#m27-a-controlled-fidelity-relaxation).

**Conceptual connection.** The explicit threshold protocol provides an achievable tradeoff, and the weighted bound limits what a local protocol can deliver.

**Canonical sources.** [Finite infidelity](../science/finite-infidelity.md)

### M29 Independent finite checks

**Central question.** What can direct state-vector calculations confirm?

**Understanding target.** Compare the finite verifier's output with the predicted probabilities and endpoint states for a two-bond chain, a chain with multiple groups, and an odd chain with one joint measurement.

**Prerequisites.** [M20](#m20-the-product-of-binomial-weights), [M23](#m23-same-sign-controlled-phases), [M25](#m25-a-neighboring-bell-measurement), [M27](#m27-a-controlled-fidelity-relaxation).

**Conceptual connection.** A numerical implementation checks representative instances through a different calculation. The polynomial proof establishes the general quantifiers.

**Canonical sources.** [Finite verifier](../code/verify_wire.py) · [Exact local yield](../science/exact-local-yield.md) · [Joint-helper measurements](../science/joint-helper.md)

### M30 The complete scientific story

**Central question.** How do phase correlations and measurement locality determine exact delivery?

**Understanding target.** Explain how the resource model leads from bond amplitudes to a unique balanced sector, why local readouts saturate its available weight, and how controlled-phase orientation or joint access changes the result. State which finite-infidelity conclusion the exact law leaves open.

**Prerequisites.** [M12](#m12-the-complete-wire-question), [M21](#m21-the-sharp-local-law), [M24](#m24-the-oriented-controlled-phase-wire), [M26](#m26-the-cost-and-reach-of-joint-readout), [M28](#m28-a-yield-and-fidelity-bound), [M29](#m29-independent-finite-checks).

**Conceptual connection.** The conclusions can be compared only after fixing the preparation gates, open calibration promise, measurement partition and required output fidelity.

**Canonical sources.** [Physical model](../science/model.md) · [Exact local yield](../science/exact-local-yield.md) · [Controlled-phase chains](../science/controlled-phase.md) · [Joint-helper measurements](../science/joint-helper.md) · [Finite infidelity](../science/finite-infidelity.md)

**Extension of M30.** Replace known groups by a family of pairings. Use M21’s product-branch constraint to explain why complex helper amplitudes enforce the same coloring as an X readout. Contrast positive generic yield with a constant-probability guarantee. [Read the extension](../science/hidden-pairings.md)
