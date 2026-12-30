# Reproduce the wire checks

The verifier requires Python 3 and NumPy. Run it from the repository root.

```sh
python code/verify_wire.py
```

The program starts from the computational-basis amplitudes of the supplied Ising chain. It applies each bond's diagonal phase, changes to the physical $`X`$ basis, and extracts the endpoint matrices directly from the state vector. This route evaluates the candidate probabilities and branch overlaps independently of the transfer-matrix formulas. [Source](../code/verify_wire.py)

| Check | Cases | What the program compares |
|---|---:|---|
| [Separate helpers](../science/exact-local-yield.md) | 49 | It varies the angles in uniform, interleaved and odd-size calibration groups. It checks outcome normalization, the balanced-record probability, and the corrected Bell overlap. The probes include the cluster-state angle and perturbations that vary one group at a time. |
| [One joint helper measurement](../science/joint-helper.md) | 40 | It projects odd chains onto the two-helper Bell basis, checks the sum over all outcomes, and compares the accepted branches and yield with the exterior-bond formula. The tested pairs include adjacent and endpoint-neighbor helpers. |
| [Product-branch determinant](../science/exact-local-yield.md) | 48 | It contracts complex single-helper bras and endpoint filters against the simulated state and compares the resulting determinant with the product identity. The random sample uses a fixed seed. |

Expected output

```text
Local protocol: 49 angle and domain cases passed
Joint-helper protocol: 40 chains, angles and helper pairs passed
Product-branch determinant: 48 direct contractions passed
```

The finite checks exercise chains with up to nine bonds. The polynomial converse proves the optimality statement for general length and an open calibration promise. The controlled-phase and finite-infidelity results have separate analytic arguments. [Exact local proof](../science/exact-local-yield.md) · [Controlled phases](../science/controlled-phase.md) · [Finite infidelity](../science/finite-infidelity.md)

## Hidden calibration pairs

From the repository root run `python3 verification/check_hidden_pairings.py`. Python 3 enumerates all perfect matchings through ten bonds, checks the reference cover and its per-coloring size, and rejects all three pairings together at four bonds. [Proof](../science/hidden-pairings.md)
