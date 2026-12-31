---
title: "Mining on Ethereum: The Rise of Proof-of-Work ERC-20 Tokens"
description: "ERC-20 mining tokens bring proof-of-work back to Ethereum post-Merge. Learn how on-chain PoW verification works and how research projects like EVMORE experiment with the model."
date: 2026-04-06
author: "Cryptuon Research contributors"
tags: [ethereum, mining, proof-of-work, erc-20, tokens]
seoKeywords: ["Ethereum mining tokens", "ERC-20 mining", "proof of work on Ethereum"]
comparison: false
draft: false
---

# Mining on Ethereum: The Rise of Proof-of-Work ERC-20 Tokens

When Ethereum completed The Merge in September 2022, it marked the end of an era. GPU miners who had sustained the network for seven years suddenly found themselves without a chain to mine. But rather than disappearing, the mining community adapted. A new category of tokens emerged: ERC-20 mining tokens that embed proof-of-work directly into smart contracts on Ethereum's proof-of-stake chain.

These tokens represent one of the most fascinating developments in cryptocurrency since The Merge. They preserve the ethos of fair distribution through computational work while leveraging Ethereum's mature smart contract infrastructure. In this article, we explore how this model works, why it resonates with the crypto community, and how the experimental EVMORE project explores the concept with its KeccakCollision puzzle.

## The Gap Left by Ethereum's Transition to Proof of Stake

Ethereum's shift to proof of stake was motivated by legitimate concerns. The network's energy consumption under proof of work was substantial, and the move to PoS reduced Ethereum's energy usage by an estimated 99.95%. Validators replaced miners, staking replaced hashing, and finality improved dramatically.

But something was lost in the transition. Proof of work wasn't just a consensus mechanism -- it was a distribution mechanism. Anyone with a GPU could participate in securing the network and receive newly minted ETH. There was no minimum stake, no lockup period, and no requirement to already hold significant capital. Mining was, in its purest form, a way to convert electricity and computation into cryptocurrency.

After The Merge, the mining community fragmented. Some miners moved to Ethereum Classic. Others switched to alternative GPU-minable chains like Ravencoin, Ergo, or Flux. Many simply turned off their rigs. But a subset of developers asked a different question: what if you could mine tokens on Ethereum itself?

## How ERC-20 Mining Tokens Work

The concept is elegant in its simplicity. An ERC-20 token smart contract contains a mining function that accepts a solution to a computational puzzle. When a miner submits a valid solution, the contract verifies it on-chain and mints new tokens to the miner's address.

Here is the general flow:

1. **Challenge generation**: The contract maintains a current mining challenge, typically derived from block data, previous solutions, or a combination of on-chain variables.
2. **Off-chain computation**: Miners work off-chain to find a solution that satisfies the contract's difficulty requirements.
3. **Solution submission**: The miner submits their solution as a transaction to the Ethereum network.
4. **On-chain verification**: The smart contract verifies the solution's validity. This is the critical step -- verification must be computationally cheap enough to execute within a transaction's gas limit while being hard enough to prevent trivial solutions.
5. **Token minting**: If the solution is valid, the contract mints new tokens and sends them to the miner.

This model has several properties that make it attractive. Distribution is provably fair -- tokens go to those who perform computational work. The entire mining history is recorded on-chain, providing full transparency. And because the tokens are standard ERC-20 contracts, existing wallets and tools can read them without custom code.

## On-Chain Verification: The Technical Challenge

The biggest technical hurdle for ERC-20 mining tokens is on-chain verification. Ethereum's gas model means that every computation in a smart contract costs money. A verification algorithm must be:

- **Asymmetric**: Easy to verify but hard to compute. Finding a solution should require significant work, but checking a solution should be cheap.
- **Gas-efficient**: Verification must fit within Ethereum's block gas limit. Complex verification routines that consume millions of gas are impractical.
- **Deterministic**: Given the same inputs, the contract must always produce the same verification result.
- **Manipulation-resistant**: Miners should not be able to predict or manipulate future challenges in ways that give them unfair advantages.

Different projects have taken different approaches to this challenge, resulting in a diverse ecosystem of mining algorithms running on Ethereum.

## Notable ERC-20 Mining Token Projects

### 0xBitcoin (0xBTC)

0xBitcoin, launched in 2018, is widely considered the pioneer of ERC-20 mining tokens. It implements a SHA-3 (Keccak-256) based mining algorithm directly in its smart contract. With a 21 million supply cap and Bitcoin-style halving, 0xBTC established the template that many subsequent projects followed.

0xBTC proved the concept was viable, but its straightforward Keccak-256 approach meant it was eventually dominated by specialized mining software and pools, reducing the accessibility that made the concept appealing in the first place.

### Other Early Experiments

Several projects explored variations on the theme. Some used different hash functions, others experimented with alternative difficulty adjustment mechanisms, and a few attempted to create mining algorithms specifically designed to resist optimization. The results were mixed, but the experimentation proved that the design space for on-chain mining was larger than initially assumed.

## Why the ERC-20 Mining Model Works

### Fair Distribution Without ICOs

The 2017-2018 ICO boom and the subsequent wave of token launches demonstrated a persistent problem: initial token distribution is almost always unfair. Whether through private sales, venture capital allocations, team reserves, or airdrop manipulation, the vast majority of token launches concentrate supply in the hands of insiders.

Mining-based distribution sidesteps these issues entirely. There is no presale, no insider allocation, and no airdrop to game. Every token is issued for verifiable computational work, as long as the contract has no admin path to mint outside the rules. This creates a distribution model that is resistant to the kind of insider manipulation that has plagued the broader crypto space.

### Leveraging Ethereum's Infrastructure

By deploying as ERC-20 contracts, mining tokens reuse the most mature smart contract tooling in existence. They work with MetaMask, Ledger and every other Ethereum wallet, and with standard developer tools for testing and verification.

Standalone mining chains must build node software, explorers and wallets from scratch. A contract-based mining token only has to write and audit one contract. The trade-off is that every proof submission and claim is a transaction on the host chain, and on Ethereum L1 that gas cost makes mining largely impractical.

### Transparent Economics

Every aspect of an ERC-20 mining token's economics is encoded in its smart contract and visible on-chain. The total supply, emission schedule, difficulty adjustments, and halving events are all verifiable by anyone. Anyone can read the rules in the source code. That transparency only helps if you also check for admin functions: many contracts, including EVMORE's current one, keep owner powers that can bypass the intended rules until they are renounced.

## EVMORE: An Experiment in the ERC-20 Mining Model

EVMORE is an open-source research project by Cryptuon Research contributors. It explores a few changes to the ERC-20 mining model. Its token is a testnet demo with no value: today it runs only on local networks, a public L2 testnet is planned ([#25](https://github.com/cryptuon/evmore/issues/25)), and any mainnet deployment would happen only by community consensus. There is no third-party audit.

### KeccakCollision: A Different Puzzle Shape

EVMORE uses KeccakCollision, a puzzle designed for cheap on-chain verification. Instead of searching for a hash below a target, miners find four ascending 32-byte values whose Keccak-256 hashes share their lowest `difficulty` bits. Difficulty starts at 8 bits.

| Property | Traditional Hash Mining | KeccakCollision |
|----------|----------------------|-----------------|
| ASIC resistance | Low (SHA-256 ASICs dominate Bitcoin) | Not benchmarked ([#6](https://github.com/cryptuon/evmore/issues/6)) |
| Verification cost | Moderate | Low (four hashes and a bit comparison) |
| Hardware needed today | Specialized hardware for Bitcoin | Any CPU at the 8-bit launch difficulty |
| Algorithm complexity | Simple threshold check | Collision pattern matching |

The hope is that at higher difficulties, collision finding would depend on memory bandwidth more than raw hash rate. That has not been measured, and there is no analysis showing the algorithm is memory-hard.

### Bitcoin-Style Supply

The contract borrows Bitcoin's supply model: a hard cap of 21 million tokens, a reward that starts at 50 tokens and halves every 210,000 mined blocks, and epochs that are at least 10 minutes apart.

The difficulty retarget does not yet work as intended. Because epochs can never be shorter than 10 minutes, difficulty can currently only fall, so issuance is limited by the timer rather than by proof of work ([#4](https://github.com/cryptuon/evmore/issues/4)).

### Known Design Issues

The project lists its open problems up front:

- Pending proofs are not bound to the submitter and can be front-run ([#1](https://github.com/cryptuon/evmore/issues/1)).
- The owner can pause the contract and enable bridge minting, which can mint without mining ([#2](https://github.com/cryptuon/evmore/issues/2)).
- Equal per-address reward shares favour Sybil addresses ([#3](https://github.com/cryptuon/evmore/issues/3)).
- Difficulty can only fall ([#4](https://github.com/cryptuon/evmore/issues/4)).

### Staged Deployment, as a Design Only

The repository describes a staged path from one chain to bridges and federated mining. These later stages are research notes, not a schedule. Earlier drafts tied each stage to a treasury balance, but the contracts have no treasury and the project makes no funding plans around the token.

## The Future of Mining on Ethereum

The ERC-20 mining token model is still in its early stages, but its trajectory is clear. As Ethereum's proof-of-stake infrastructure matures and Layer 2 networks reduce transaction costs, the economics of on-chain mining will only improve.

Several trends are likely to shape this space in the coming years:

### Layer 2 Mining

As Layer 2 networks like Arbitrum, Base, and Optimism reduce transaction costs, mining tokens will increasingly support submissions on these networks. Lower gas costs mean that smaller participants can afford to submit proofs, which could decentralize token distribution.

### Cross-Chain Mining

Some research designs, including EVMORE's federated-mining notes, sketch miners submitting solutions on several chains while keeping one token supply. None of this is built or deployed.

### Improved Algorithms

The design space for on-chain mining algorithms is still largely unexplored. Future innovations in zero-knowledge proofs, verifiable delay functions, and other cryptographic primitives could enable entirely new categories of mining puzzles that are even more efficient to verify on-chain.

## Conclusion

The rise of ERC-20 mining tokens demonstrates that proof of work is not just a consensus mechanism -- it is a distribution philosophy. By embedding computational puzzles directly into smart contracts, research projects like EVMORE explore how to keep mining fair and accessible on top of existing smart contract platforms.

For developers and researchers interested in fair distribution, ERC-20 mining tokens are one of the more interesting design spaces since The Merge. The gap left by Ethereum's transition to proof of stake has been filled not by abandoning mining, but by reimagining it for a new era.

If you are a developer interested in novel token distribution mechanisms, or simply someone who believes that fair launch principles still matter, the ERC-20 mining token space is worth studying. EVMORE's code is open source and runs on a local network today; its token is a testnet demo with no value.
