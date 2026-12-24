"""Pure-Python tests for mining pool share and block solution validation."""

import hashlib
import random

import pytest

from scripts.generate_mining_solution import generate_mining_solution
from scripts.mining.keccak_collision import verify_solution
from scripts.mining.mining_pool import DigitalGoldMiningPool, Share

POOL_ADDRESS = "0x1234567890abcdef1234567890abcdef12345678"
MINER_ADDRESS = "0xf39Fd6e51aad88F6F4ce6aB8827279cffFb92266"
CHALLENGE = bytes.fromhex("ab" * 32)


@pytest.fixture
def pool():
    pool = DigitalGoldMiningPool(POOL_ADDRESS)
    pool.register_miner(MINER_ADDRESS, "conn-1")
    return pool


@pytest.fixture
def work(pool):
    # Higher than share_difficulty so an ordinary share is not a block solution
    return pool.generate_work(epoch=1, challenge=CHALLENGE, difficulty=12)


def make_share(work, solution):
    return Share(
        job_id=work.job_id,
        miner_address=MINER_ADDRESS,
        solution=solution.hex(),
        nonce=0,
        timestamp=0.0,
        difficulty=work.difficulty,
        is_valid=False,
    )


def sha256_solution(challenge: bytes, difficulty: int) -> bytes:
    """Build four ascending values matching under SHA-256 (not Keccak-256)."""
    mask = (1 << difficulty) - 1
    values = []
    target = None
    candidate_int = 0
    while len(values) < 4:
        candidate_int += 1
        candidate = candidate_int.to_bytes(32, "big")
        bits = int.from_bytes(
            hashlib.sha256(challenge + candidate).digest(), "big"
        ) & mask
        if target is None:
            target = bits
            values.append(candidate)
        elif bits == target:
            values.append(candidate)
    return b"".join(values)


def test_valid_share_is_accepted(pool, work):
    random.seed(1)
    solution = generate_mining_solution(CHALLENGE, pool.share_difficulty)

    assert verify_solution(CHALLENGE, solution, pool.share_difficulty)
    assert pool.validate_share(make_share(work, solution))
    assert pool.submit_share(make_share(work, solution))["status"] == "accepted"


def test_random_share_is_rejected(pool, work):
    random.seed(2)
    solution = random.randbytes(128)

    assert not verify_solution(CHALLENGE, solution, pool.share_difficulty)
    assert not pool.validate_share(make_share(work, solution))
    assert pool.submit_share(make_share(work, solution))["status"] == "rejected"


def test_out_of_order_values_are_rejected(pool, work):
    random.seed(3)
    solution = generate_mining_solution(CHALLENGE, pool.share_difficulty)
    values = [solution[i:i + 32] for i in range(0, 128, 32)]

    # Swapping two values keeps the matching Keccak bits, but breaks ordering
    swapped = b"".join([values[1], values[0], values[2], values[3]])
    assert not verify_solution(CHALLENGE, swapped, pool.share_difficulty)
    assert not pool.validate_share(make_share(work, swapped))
    assert pool.submit_share(make_share(work, swapped))["status"] == "rejected"

    # Duplicate values are not strictly ascending either
    duplicated = b"".join([values[0], values[0], values[2], values[3]])
    assert not pool.validate_share(make_share(work, duplicated))


def test_sha256_collision_is_rejected(pool, work):
    difficulty = pool.share_difficulty
    solution = sha256_solution(CHALLENGE, difficulty)
    values = [solution[i:i + 32] for i in range(0, 128, 32)]
    mask = (1 << difficulty) - 1
    sha_bits = {
        int.from_bytes(hashlib.sha256(CHALLENGE + value).digest(), "big") & mask
        for value in values
    }
    assert len(sha_bits) == 1  # would pass the old SHA-256 check

    assert not verify_solution(CHALLENGE, solution, difficulty)
    assert not pool.validate_share(make_share(work, solution))
    assert pool.submit_share(make_share(work, solution))["status"] == "rejected"


def test_block_solution_uses_work_difficulty(pool, work):
    random.seed(4)
    block_solution = generate_mining_solution(CHALLENGE, work.difficulty)

    assert verify_solution(CHALLENGE, block_solution, work.difficulty)
    assert pool._check_block_solution(make_share(work, block_solution), work)
    assert pool.submit_share(make_share(work, block_solution))["status"] == "block_found"
    assert pool.blocks_found == 1

    # A share that only meets the lower share difficulty is not a block solution
    random.seed(5)
    share_solution = generate_mining_solution(CHALLENGE, pool.share_difficulty)
    assert verify_solution(CHALLENGE, share_solution, pool.share_difficulty)
    assert not verify_solution(CHALLENGE, share_solution, work.difficulty)
    assert not pool._check_block_solution(make_share(work, share_solution), work)
