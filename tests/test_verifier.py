"""Direct tests for KeccakCollisionVerifier.verify_solution edge cases (issue #20)."""

import pytest
from ape import accounts, chain, project
from eth_hash.auto import keccak

from scripts.generate_mining_solution import generate_mining_solution

CHALLENGE = bytes.fromhex("11" * 32)


@pytest.fixture(scope="session", autouse=True)
def setup():
    chain.provider.connect()
    accounts.init_test_account(
        index=0,
        private_key="0xac0974bec39a17e36ba4a6b4d238ff944bacb478cbed5efcae784d7bf4f2ff80",
        address="0xf39Fd6e51aad88F6F4ce6aB8827279cffFb92266",
    )
    accounts.init_test_account(
        index=1,
        private_key="0x59c6995e998f97a5a0044966f0945389dc9e86dae88c7a8412f4603b6b78690d",
        address="0x70997970C51812dc3A010C7d01b50e0d17dc79C8",
    )
    yield


@pytest.fixture(scope="session")
def owner():
    return accounts.test_accounts[0]


@pytest.fixture
def verifier(owner):
    return owner.deploy(project.KeccakCollisionVerifier)


def _solution(difficulty, seed):
    import random

    random.seed(seed)
    return generate_mining_solution(CHALLENGE, difficulty)


def _bits(value, difficulty):
    mask = (1 << difficulty) - 1
    return int.from_bytes(keccak(CHALLENGE + value), "big") & mask


def _values(solution):
    return [solution[i : i + 32] for i in range(0, 128, 32)]


@pytest.mark.parametrize("difficulty,seed", [(1, 11), (8, 12), (16, 13)])
def test_valid_solutions_pass(verifier, difficulty, seed):
    solution = _solution(difficulty, seed)
    assert verifier.verify_solution(CHALLENGE, solution, difficulty) is True


def test_one_value_changed_fails(verifier):
    solution = _solution(8, 21)
    values = _values(solution)
    target = _bits(values[0], 8)
    changed = None
    for byte in range(256):
        candidate = bytearray(values[3])
        candidate[-1] = byte
        candidate = bytes(candidate)
        if (
            int.from_bytes(candidate, "big") > int.from_bytes(values[2], "big")
            and _bits(candidate, 8) != target
        ):
            changed = candidate
            break
    assert changed is not None
    mutated = b"".join(values[:3] + [changed])
    assert verifier.verify_solution(CHALLENGE, mutated, 8) is False


def test_swapped_values_fail(verifier):
    values = _values(_solution(8, 22))
    swapped = b"".join([values[1], values[0], values[2], values[3]])
    assert verifier.verify_solution(CHALLENGE, swapped, 8) is False


def test_equal_values_fail(verifier):
    values = _values(_solution(8, 23))
    duplicated = b"".join([values[0], values[0], values[2], values[3]])
    assert verifier.verify_solution(CHALLENGE, duplicated, 8) is False


def test_difficulty_zero_accepts_any_four_ascending_values(verifier):
    values = [i.to_bytes(32, "big") for i in (1, 2, 3, 4)]
    assert verifier.verify_solution(CHALLENGE, b"".join(values), 0) is True
    assert (
        verifier.verify_solution(CHALLENGE, b"".join(reversed(values)), 0) is False
    )


def test_difficulties_32_33_and_256_require_more_matching_bits(verifier):
    solution = _solution(16, 24)
    assert verifier.verify_solution(CHALLENGE, solution, 16) is True
    for difficulty in (32, 33, 256):
        assert verifier.verify_solution(CHALLENGE, solution, difficulty) is False


def test_difficulty_257_reverts_on_mask_underflow(verifier):
    solution = _solution(16, 25)
    with pytest.raises(Exception):
        verifier.verify_solution(CHALLENGE, solution, 257)


def test_short_96_byte_solution_reverts_in_slice(verifier):
    solution = _solution(8, 26)[:96]
    with pytest.raises(Exception):
        verifier.verify_solution(CHALLENGE, solution, 8)
