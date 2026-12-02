#!/usr/bin/env python3
"""Verify the wire yields by direct state simulation. Requires Python 3 and NumPy."""

from itertools import product
from math import comb, cos, sin, sqrt

import numpy as np


ATOL = 3e-13
HADAMARD = np.array([[1, 1], [1, -1]]) / sqrt(2)


def wire_in_x_basis(angles):
    """Apply all ZZ phases in the computational basis, then change basis."""
    qubits = len(angles) + 1
    bits = np.indices((2,) * qubits, sparse=True)
    signs = [1 - 2 * bit for bit in bits]
    phase = sum(angle * left * right for angle, left, right in zip(angles, signs, signs[1:]))
    state = np.exp(1j * phase) / sqrt(2**qubits)

    for axis in range(qubits):
        state = np.moveaxis(np.tensordot(HADAMARD, state, axes=(1, axis)), 0, axis)
    return state


def bond_history(record):
    """Recover the history whose first bond bit is zero."""
    history = [0]
    for bit in record:
        history.append(history[-1] ^ bit)
    return history


def is_balanced(history, domains):
    for domain in set(domains):
        occupied = [bit for bit, label in zip(history, domains) if label == domain]
        if 2 * sum(occupied) != len(occupied):
            return False
    return True


def endpoint_branch(state, record):
    return state[(slice(None), *record, slice(None))]


def probability(branch):
    return float(np.vdot(branch, branch).real)


def bell_overlap(branch, endpoint_parity, relative_phase=1):
    """Return the squared overlap of an unnormalized branch with a fixed Bell state."""
    overlap = (
        branch[0, endpoint_parity] + np.conj(relative_phase) * branch[1, 1 ^ endpoint_parity]
    ) / sqrt(2)
    return float(abs(overlap) ** 2)


def verify_local_protocol(domains):
    """Check yield and identify precisely the records robust to independent drifts."""
    labels = sorted(set(domains))
    center = [np.pi / 4] * len(labels)
    probes = [center]
    for label in labels:
        varied = center.copy()
        varied[label] = 0.34
        probes.append(varied)
    probes.append([0.87 + 0.041 * label for label in labels])

    records = list(product((0, 1), repeat=len(domains) - 1))
    records_with_unit_fidelity = set(records)
    accepted = {record for record in records if is_balanced(bond_history(record), domains)}

    for probe_index, probe in enumerate(probes):
        state = wire_in_x_basis([probe[label] for label in domains])
        total_probability = 0.0
        accepted_probability = 0.0
        for record in records:
            branch = endpoint_branch(state, record)
            weight = probability(branch)
            history = bond_history(record)
            # Complementary bond histories have a known relative phase even when
            # their magnitudes differ or the chain has an odd number of bonds.
            relative_phase = 1j ** ((len(history) - 2 * sum(history)) % 4)
            overlap = bell_overlap(branch, history[-1], relative_phase)
            if not np.isclose(overlap / weight, 1.0, atol=ATOL, rtol=0):
                records_with_unit_fidelity.discard(record)
            if record in accepted:
                np.testing.assert_allclose(bell_overlap(branch, history[-1]), weight, atol=ATOL, rtol=0)
                accepted_probability += weight
            total_probability += weight

        expected = 1.0
        for label in labels:
            size = domains.count(label)
            if size % 2:
                expected = 0.0
                break
            expected *= comb(size, size // 2) * (abs(sin(2 * probe[label])) / 2) ** size
        np.testing.assert_allclose(total_probability, 1.0, atol=ATOL, rtol=0)
        np.testing.assert_allclose(accepted_probability, expected, atol=ATOL, rtol=0)
        if probe_index == 0:
            assert records_with_unit_fidelity == set(records)

    assert accepted == records_with_unit_fidelity, (domains, accepted, records_with_unit_fidelity)
    return len(probes)


def verify_joint_protocol(bonds, angle, first_helper, second_helper):
    """Check the Bell measurement on two helpers, including every measured outcome."""
    state = wire_in_x_basis([angle] * bonds)
    exterior = bonds - (second_helper - first_helper)
    total_probability = 0.0
    accepted_probability = 0.0

    for record in product((0, 1), repeat=bonds - 1):
        # The joint Bell outcome pairs this helper X string with one in which both
        # selected bits are flipped. Enumerate each pair once.
        if record[first_helper]:
            continue
        partner = list(record)
        partner[first_helper] ^= 1
        partner[second_helper] ^= 1

        history = bond_history(record)
        exterior_history = history[: first_helper + 1] + history[second_helper + 1 :]
        assert len(exterior_history) == exterior
        for sign in (-1, 1):
            branch = (endpoint_branch(state, record) + sign * endpoint_branch(state, partner)) / sqrt(2)
            weight = probability(branch)
            total_probability += weight
            if 2 * sum(exterior_history) == exterior:
                np.testing.assert_allclose(bell_overlap(branch, history[-1], sign), weight, atol=ATOL, rtol=0)
                accepted_probability += weight

    expected = 0.0
    if exterior % 2 == 0:
        expected = comb(exterior, exterior // 2) * (abs(sin(2 * angle)) / 2) ** exterior
    np.testing.assert_allclose(total_probability, 1.0, atol=ATOL, rtol=0)
    np.testing.assert_allclose(accepted_probability, expected, atol=ATOL, rtol=0)


def verify_product_branch_determinant(bonds, rng):
    """Contract arbitrary complex helper bras against the directly simulated state."""
    angles = rng.uniform(0.28, 0.85, bonds)
    state = wire_in_x_basis(angles)
    expected = np.prod([1j * cos(angle) * sin(angle) for angle in angles])
    for _ in range(bonds - 1):
        bra = rng.normal(size=2) + 1j * rng.normal(size=2)
        bra /= np.linalg.norm(bra)
        state = np.tensordot(bra, state, axes=(0, 1))
        expected *= bra[0] ** 2 - bra[1] ** 2

    left = np.array([[0.53, -0.15j], [0.19, 0.57]])
    right = np.array([[0.62, 0.25], [0.03j, 0.45]])
    branch = left @ state @ right.T
    expected *= np.linalg.det(left) * np.linalg.det(right)
    np.testing.assert_allclose(np.linalg.det(branch), expected, atol=1e-16, rtol=1e-10)


def main():
    domain_layouts = [[0] * bonds for bonds in range(1, 10)]
    domain_layouts.extend([
        [0, 1, 0, 1],
        [0, 0, 0, 1, 1, 1],
        [0, 1, 2, 0, 1, 2],
        [0, 1, 0, 1, 0],
        [0, 0, 1, 2, 1, 2, 0, 0],
    ])
    local_checks = sum(verify_local_protocol(domains) for domains in domain_layouts)

    joint_checks = 0
    for bonds in (3, 5, 7, 9):
        for angle in (0.22, 0.59, np.pi / 4, 0.93):
            helper_pairs = {(0, 1), (0, bonds - 2), ((bonds - 3) // 2, (bonds - 1) // 2)}
            for first_helper, second_helper in sorted(helper_pairs):
                verify_joint_protocol(bonds, angle, first_helper, second_helper)
                joint_checks += 1

    rng = np.random.default_rng(42)
    determinant_checks = 0
    for bonds in range(1, 9):
        for _ in range(6):
            verify_product_branch_determinant(bonds, rng)
            determinant_checks += 1

    print(f"Local protocol: {local_checks} angle and domain cases passed")
    print(f"Joint-helper protocol: {joint_checks} chains, angles and helper pairs passed")
    print(f"Product-branch determinant: {determinant_checks} direct contractions passed")


if __name__ == "__main__":
    main()
