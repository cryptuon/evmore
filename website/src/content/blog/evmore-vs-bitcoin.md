---
title: "EVMORE vs Bitcoin: Comparing Two Fixed-Supply Designs"
description: "EVMORE's experimental contract copies Bitcoin's 21M cap and halving schedule, but differs in mining puzzle, architecture, admin powers and maturity. An honest side-by-side."
date: 2026-04-02
author: "Cryptuon Research contributors"
tags: [EVMORE, Bitcoin, supply-design, comparison, mining]
seoKeywords: ["EVMORE vs Bitcoin", "Bitcoin supply design comparison", "mineable ERC-20"]
comparison: true
draft: false
---

Bitcoin showed that a scarce, digitally native asset can be issued by proof-of-work mining with no issuer and no premine. Since 2009 its rules have run as written.

EVMORE is an open-source research project that borrows Bitcoin's supply numbers (a 21 million cap, a 50-unit starting reward, halving every 210,000 mined blocks) and puts them into a Vyper smart contract. It makes different choices about where the rules live, how mining works and how rewards are split.

This article compares the two designs honestly. They are not comparable as assets: Bitcoin is a running network, while EVMORE is an experiment whose token has no value.

> **Status:** EVMORE's token is a testnet research demo with no value. It is not deployed to mainnet and today runs only on local networks; a public L2 testnet is planned ([#25](https://github.com/cryptuon/evmore/issues/25)). Any mainnet deployment would happen only by community consensus. There is no third-party audit, and the owner keeps significant powers until they are renounced ([#2](https://github.com/cryptuon/evmore/issues/2)).

## The Shared Ideas

### Fixed Supply

Both designs cap supply at 21 million units. In Bitcoin, the cap is enforced by the node software every participant runs. In EVMORE, `MAX_SUPPLY` is checked by the contract on every mint.

### Halving Schedule

Both reduce the reward by half at regular intervals. Bitcoin halves every 210,000 blocks. EVMORE halves every 210,000 mined blocks, where a mined block is one closed epoch of at least 10 minutes.

### Proof of Work

Both issue new units to miners who present valid proof-of-work solutions. Neither design, on its own, says anything about what those units are worth.

### Fair Launch

Bitcoin had no premine, ICO or allocation. EVMORE's design also has none, with one caveat that matters: until the owner role is renounced, the owner can enable bridge minting, which can mint up to the cap without mining ([#2](https://github.com/cryptuon/evmore/issues/2)). EVMORE's fair launch only holds once those powers are removed.

## Side-by-Side Comparison

| Feature | Bitcoin (BTC) | EVMORE (experimental contract) |
|---|---|---|
| **Status** | Running network since 2009 | Research project, local networks only |
| **Maximum supply** | 21,000,000 BTC | 21,000,000 |
| **Emission** | Block rewards with halving | Epoch rewards with halving |
| **Mining puzzle** | SHA-256 (double hash below target) | KeccakCollision (4 hashes sharing low bits) |
| **ASIC resistance** | No, fully ASIC-dominated | Unknown, not benchmarked ([#6](https://github.com/cryptuon/evmore/issues/6)) |
| **Architecture** | Independent Layer 1 blockchain | ERC-20 contract on an EVM chain |
| **Consensus** | Nakamoto consensus | The host chain's consensus |
| **Block spacing** | ~10 minutes, set by difficulty | At least 10 minutes per epoch, set by a timer |
| **Difficulty adjustment** | Works | Can currently only fall ([#4](https://github.com/cryptuon/evmore/issues/4)) |
| **Reward recipient** | One block winner | Split equally among up to 100 submitters ([#3](https://github.com/cryptuon/evmore/issues/3)) |
| **Front-running** | Not applicable | Pending proofs can be front-run ([#1](https://github.com/cryptuon/evmore/issues/1)) |
| **Admin powers** | None | Owner can pause and enable bridge minting until renounced |
| **Audit and review** | Many years of public review | No third-party audit |
| **Programmability** | Bitcoin Script (limited) | Full EVM |

## Where They Diverge

### Mining Puzzle

**Bitcoin's SHA-256 mining** is dominated by ASICs from a few manufacturers. Competitive mining needs specialised hardware and cheap electricity.

**EVMORE's KeccakCollision** asks for four ascending 32-byte values whose Keccak-256 hashes share their lowest `difficulty` bits. The design hypothesis is that at higher difficulties, collision finding would depend on memory bandwidth more than on raw hashing, which could favour general-purpose hardware. That has not been measured, and there is no analysis showing the algorithm is memory-hard ([#6](https://github.com/cryptuon/evmore/issues/6)). At today's 8-bit starting difficulty, any CPU finds a solution in a few hundred hashes.

### Architecture

**Bitcoin is an independent Layer 1.** It depends on no other system, which gives it maximum sovereignty.

**EVMORE is a contract on an existing chain.** It reuses the host chain's consensus, wallets and tooling, and it depends on that chain and on the contract being correct. Every proof submission and reward claim is a transaction that costs gas; on Ethereum L1 that makes mining largely impractical, which is why the roadmap looks at cheaper L2s.

### Programmability

**Bitcoin's programmability is deliberately limited**, with the community prioritising simplicity and security.

**EVMORE's rules are ordinary contract code.** Mining verification, epoch handling and reward claiming are all readable Vyper. That makes the design easy to inspect and fork. It also means admin functions in the same contract can override the rules until they are removed.

### Security Model

**Bitcoin's security** comes from its own proof-of-work hash rate.

**EVMORE's token transactions** are secured by the host chain. Mining only decides who receives new tokens, so its security question is narrower: can the verifier, the epoch logic and the reward split be gamed? Today the honest answer is partly yes (#1, #3, #4).

### Energy Use

Bitcoin's energy use follows from its ASIC competition and the value of its rewards. EVMORE's mining energy at the 8-bit launch difficulty is negligible, but that says more about the current difficulty bug (#4) than about the algorithm. A meaningful comparison needs the benchmark in [#6](https://github.com/cryptuon/evmore/issues/6).

## Honest Assessment

**Bitcoin has a long track record.** Its rules have run for more than 17 years under adversarial conditions, with no admin keys.

**EVMORE is an early research project.** Its contracts have no third-party audit. Its difficulty adjustment does not yet work as intended. Its reward split favours Sybil addresses, proofs can be front-run, and the owner keeps powers that can bypass mining. The project lists these problems openly and is working on them before any public deployment.

EVMORE is not an alternative to Bitcoin as an asset. It is an attempt to express the same supply principles (fixed cap, proof-of-work distribution, no premine) as a smart contract, and to find out what it takes to make that credible.

## Conclusion

Bitcoin and EVMORE share a supply design: a 21 million cap, halving and proof-of-work distribution. Bitcoin implements it as an independent network that has worked for over a decade. EVMORE implements it as an experimental contract that still has open design problems.

If you are interested in how fixed-supply rules can be expressed in a smart contract, EVMORE's code and issues are open on [GitHub](https://github.com/cryptuon/evmore). Its token is a testnet demo with no value.
