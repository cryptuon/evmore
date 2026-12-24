"""Python implementation of KeccakCollisionVerifier.vy.

Used by the mining pool so off-chain share validation follows the same rule
as on-chain proof verification.
"""

from eth_hash.auto import keccak

K: int = 4
VALUE_SIZE: int = 32
SOLUTION_SIZE: int = K * VALUE_SIZE


def verify_solution(challenge: bytes, solution: bytes, difficulty: int) -> bool:
    """Mirror KeccakCollisionVerifier.verify_solution.

    Parses K 32-byte values in strictly ascending order and checks that
    Keccak-256(challenge ++ value) has the same low `difficulty` bits for all
    of them.
    """
    if len(challenge) != VALUE_SIZE or len(solution) != SOLUTION_SIZE:
        return False
    if difficulty < 0 or difficulty > 256:
        return False

    values = []
    for i in range(K):
        start_pos = i * VALUE_SIZE
        value = solution[start_pos:start_pos + VALUE_SIZE]
        values.append(value)

        # Check ascending order
        if i > 0:
            if int.from_bytes(values[i], "big") <= int.from_bytes(values[i - 1], "big"):
                return False

    # Create bit mask for matching (mirrors the contract's difficulty branches)
    if difficulty <= 32:
        mask = (1 << difficulty) - 1
    else:
        mask = ((1 << 256) - 1) >> (256 - difficulty)

    # Calculate hashes and verify bit matches
    first_hash = None
    for i in range(K):
        hash_result = keccak(challenge + values[i])
        bits = int.from_bytes(hash_result, "big") & mask

        if i == 0:
            first_hash = bits
        elif bits != first_hash:
            return False

    return True
