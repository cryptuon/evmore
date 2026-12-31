---
title: "KeccakCollision: A Collision-Based Proof-of-Work Puzzle Verified On-Chain"
description: "KeccakCollision asks miners to find 4 ascending values whose Keccak-256 hashes share their lowest difficulty bits, and a 62-line Vyper contract verifies the result on-chain. How it works, what is known and what is not yet measured."
date: 2026-03-31
author: "Cryptuon Research contributors"
tags: [mining, KeccakCollision, proof-of-work, algorithm, cryptography]
seoKeywords: ["KeccakCollision algorithm", "KeccakCollision mining", "collision proof of work"]
comparison: false
draft: false
---

> **Status.** KeccakCollision is the mining puzzle in EVMORE, an experimental research project. EVMORE's token is a testnet demo with no value and is not deployed to mainnet; today it runs only on local networks. There has been no third-party audit, and any mainnet deployment would happen only by community consensus.

Proof of work has been the backbone of cryptocurrency security since Bitcoin's launch in 2009. The idea is simple: require miners to spend computation solving a puzzle that is expensive to solve and cheap to check. The specific puzzle design determines what hardware is competitive and how verification works.

KeccakCollision takes a different approach from the hash-prefix mining used by Bitcoin and most other proof-of-work systems. Instead of searching for a single hash below a numerical target, it asks miners to find several values whose hashes agree on specific bits. That structure makes the check simple enough to run inside a smart contract.

This article explains how KeccakCollision works, why its parameters are what they are, and which of its hoped-for properties still need to be measured.

## Understanding Traditional Proof of Work

### Hash-Prefix Mining

Bitcoin and most PoW cryptocurrencies use hash-prefix (target-based) mining:

1. The miner takes a block header containing transaction data and a nonce.
2. The miner computes a cryptographic hash of this data (double SHA-256 for Bitcoin).
3. If the resulting hash, read as a number, is below a target, the solution is valid.
4. If not, the miner changes the nonce and tries again.

Difficulty is controlled by adjusting the target. The process is simple and has proven robust for nearly two decades.

Each attempt is completely independent: there is no state to keep between guesses and no large dataset to reference. That makes it straightforward to build ASICs that do nothing but hash at extreme speed.

### The Specialization Problem

Bitcoin's SHA-256 mining is dominated by ASICs that are vastly more efficient per watt than general-purpose CPUs. CPU and GPU mining of Bitcoin is no longer meaningful, and mining is concentrated among a few hardware makers and large operations.

## How KeccakCollision Works

### The Core Concept

Instead of finding one hash that meets a target, a miner must find **K = 4 strictly ascending 32-byte values** whose Keccak-256 hashes, each combined with the current challenge, share their **lowest `difficulty` bits**. In EVMORE's contracts, difficulty starts at 8 bits.

In plain terms: find four different inputs where `keccak256(challenge || value)` ends in the same bit pattern for all four.

### Step-by-Step

**Step 1: Read the challenge.** The token contract exposes a challenge that changes with each mining epoch, so work is tied to the current contract state.

**Step 2: Generate candidate hashes.** The miner computes, for many candidate values:

```
hash_i = keccak256(challenge || value_i)
```

and keeps the lowest `difficulty` bits of each.

**Step 3: Search for a four-way match.** The miner looks for four values that land on the same low-bit pattern. With `difficulty` bits there are 2^difficulty possible patterns; at the launch difficulty of 8 that is only 256 buckets.

**Step 4: Submit the solution.** The miner sorts the four values in ascending order and submits the 128 bytes with `submitProof` (or up to 10 solutions with `submitProofBatch`).

**Step 5: On-chain verification.** The token contract calls the KeccakCollisionVerifier, which recomputes the four hashes, applies the bit mask and confirms all four match and that the values are strictly ascending. The token contract separately rejects any solution hash it has already seen. When the epoch closes, `claimReward` mints the reward to the recorded submitters.

### Why the Parameters Matter

**Difficulty (bit width).** More matching bits means more possible patterns and harder searches. The contract retargets difficulty, but in the current design it can only fall, so it stays at the 8-bit floor and issuance is limited by the 10-minute epoch timer rather than by proof of work ([#4](https://github.com/cryptuon/evmore/issues/4)).

**K (number of values).** Requiring four matching values instead of two makes the search harder than a simple birthday collision.

**Ascending order.** Requiring strictly ascending values rules out trivial variations of the same set.

## Memory-Hardness: The Hypothesis, Not Yet Measured

A common argument for collision-search puzzles is that they are memory-hard: an efficient search stores previously computed hashes and checks new ones against them, and memory bandwidth is much harder to accelerate with custom chips than raw hashing.

That argument is plausible in general, but it has **not** been established for KeccakCollision at its current parameters. At 8 bits there are only 256 buckets, so a lookup table is tiny and a CPU finds a solution in a few hundred hashes. Whether the puzzle stays memory-bound at higher difficulties, and how it compares with specialized hardware, needs a real benchmark. That work is tracked in [#6](https://github.com/cryptuon/evmore/issues/6).

### How Other Algorithms Approach Memory-Hardness

- **Ethash (legacy Ethereum)** required a large DAG dataset (several GB) that miners accessed randomly during hashing.
- **RandomX (Monero)** executes random programs that exercise cache, branch prediction and floating-point units.
- **Autolykos (Ergo)** builds on a k-sum style problem with a large table.

These designs were benchmarked extensively over years. KeccakCollision is at the start of that process.

## On-Chain Verification

The property that is solid today is that verification runs entirely inside a smart contract.

### How It Works

The KeccakCollisionVerifier is a 62-line Vyper contract. For a submitted 128-byte solution it:

1. Splits the solution into four 32-byte values.
2. Checks that the values are strictly ascending.
3. Computes `keccak256(challenge || value)` for each value.
4. Masks each hash to its lowest `difficulty` bits.
5. Confirms all four masked values are identical.

Replay protection lives in the token contract, which records the hash of every accepted solution. Because Keccak-256 is native to the EVM, verification needs no custom precompiles or cryptographic libraries.

### Why It Matters

Most proof-of-work systems verify work in their own node software. On-chain verification means the issuance rules are written in a short contract that anyone can read and check, rather than enforced by a server you have to trust.

That transparency has limits worth stating: the token contract also has an owner who, until ownership is renounced, can pause the contract and switch on bridge minting ([#2](https://github.com/cryptuon/evmore/issues/2)). A pending proof is also not yet bound to the submitter and can be front-run ([#1](https://github.com/cryptuon/evmore/issues/1)).

## KeccakCollision vs Other PoW Algorithms

| Property | SHA-256 (Bitcoin) | RandomX (Monero) | KAWPOW (Ravencoin) | KeccakCollision (EVMORE) |
|---|---|---|---|---|
| **PoW Type** | Hash-prefix | Hash-prefix (random program) | Hash-prefix (random program) | Collision search (4 values) |
| **ASIC Resistance** | None (ASIC dominated) | Strong (CPU-optimized) | Strong (GPU-optimized) | Not yet benchmarked (#6) |
| **Target Hardware** | ASIC | CPU | GPU | Any CPU at current difficulty |
| **Memory-Hard** | No | Yes (L3 cache dependent) | Moderate (GPU VRAM) | Unproven; low at 8 bits |
| **On-Chain Verifiable** | No | No | No | Yes (EVM contract) |
| **Hash Function** | SHA-256 (double) | RandomX (AES, floating point) | Keccak + ProgPoW | Keccak-256 |
| **Difficulty Adjustment** | Every 2016 blocks | Every block | Every block | Retarget exists but can only fall (#4) |

### Key Differences

**Collision vs. prefix.** Hash-prefix mining is a one-dimensional search: find any hash below a target. Collision mining asks for several hashes that agree on specific bits, which changes the search strategy.

**Smart contract native.** KeccakCollision is designed to run inside the EVM, and its parameters were chosen partly to keep verification gas low.

**Keccak-256 base.** Using the EVM's own hash function means verification needs nothing beyond standard opcodes.

## The Mathematics Behind Collision Difficulty

### Birthday Paradox for Pairs

To find two values that match on N bits, you need roughly 2^(N/2) random samples. For N = 8 that is about 16; for N = 16, about 256.

### Extending to K = 4

Finding four values in the same bucket takes more samples than finding a pair. With 2^N buckets, a simple approach keeps a count per bucket and stops when any bucket reaches four. The expected work grows with N and K, and a miner can trade memory for computation. How that trade-off plays out on real hardware is exactly what [#6](https://github.com/cryptuon/evmore/issues/6) needs to measure.

### Difficulty Adjustment

The token contract contains a Bitcoin-style retarget every 2,016 blocks (clamped to 4x either way) and a congestion adjustment. Because epochs can never be shorter than 10 minutes, the retarget can currently only lower difficulty. Fixing that is [#4](https://github.com/cryptuon/evmore/issues/4).

## Practical Notes for People Experimenting

### Hardware

At the current difficulty, any computer that can run the development tools can mine on a local network. No GPU is needed.

### Software

The repository includes reference mining scripts in Python, including `scripts/demo_mining.py`, which mines against a local Hardhat node. Because verification is on-chain, anyone can write a miner in any language.

### Gas

Every submission and every claim is an on-chain transaction. On Ethereum L1 that cost would dominate the work itself, which is why EVMORE's roadmap targets an L2 testnet ([#25](https://github.com/cryptuon/evmore/issues/25)). Mining EVMORE produces only test tokens with no value.

## Conclusion

KeccakCollision is a genuinely different shape of proof-of-work puzzle: find four ascending values whose Keccak-256 hashes agree on their lowest bits, checked by a contract short enough to read in one sitting. Its on-chain verification works today on local networks.

Its other hoped-for properties, memory-hardness and ASIC resistance in particular, are hypotheses until they are benchmarked. If you want to help measure them, or to review the verifier, the code and the open issues are on [GitHub](https://github.com/cryptuon/evmore).
