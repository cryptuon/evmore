---
title: "EVMORE Supply Design: 21 Million Cap, Bitcoin-Style Halving"
description: "How EVMORE's experimental contract issues tokens: 21M hard cap, halving every 210,000 mined blocks, 10-minute epochs, reward claiming, difficulty adjustment as it actually behaves, and the known open issues."
date: 2026-04-09
author: "Cryptuon Research contributors"
tags: [EVMORE, tokenomics, halving, supply, mining-rewards]
seoKeywords: ["EVMORE tokenomics", "EVMORE halving", "EVMORE supply schedule"]
comparison: false
draft: false
---

# EVMORE Supply Design: 21 Million Cap, Bitcoin-Style Halving

This article walks through how EVMORE's Vyper contract (`contracts/EvmoreToken.vy`) issues tokens: the supply cap, the halving schedule, epochs, reward claiming and difficulty adjustment. It describes the code as it is today, including what does not work yet.

> **Status:** EVMORE is an experimental research project by Cryptuon Research contributors. The token is a testnet demo with no value. It is not deployed to mainnet and today runs only on local networks; a public L2 testnet is planned ([#25](https://github.com/cryptuon/evmore/issues/25)). Any mainnet deployment would happen only by community consensus. There is no third-party audit, and this article makes no claims about price, returns or income.

## The 21 Million Hard Cap

`MAX_SUPPLY` is a constant of 21,000,000 tokens (18 decimals). Every mint path checks it: `claimReward` asserts `totalSupply + reward <= MAX_SUPPLY`, and so does the bridge mint function.

The cap itself cannot be changed. Who can mint below the cap is a separate question. Until the owner role is renounced, the owner can enable bridge minting, and once enabled, the bridge address can mint up to the cap to anyone without mining. There is no function to switch it off again ([#2](https://github.com/cryptuon/evmore/issues/2)). Fair launch only holds once these powers are removed.

### Why 21 Million?

The number mirrors Bitcoin so the supply model is familiar and easy to compare. It is a design choice for a research experiment. A supply cap does not give a token value.

## The Halving Schedule

The reward per mined block starts at `INITIAL_REWARD` = 50 tokens and halves every `HALVING_BLOCKS` = 210,000 mined blocks. In the contract, a "mined block" is one closed epoch (see below), not an Ethereum block.

| Era | Reward per Mined Block | Cumulative Supply at End of Era | % of Cap |
|-----|-----------------------|---------------------------------|----------|
| 1 | 50 | 10,500,000 | 50.0% |
| 2 | 25 | 15,750,000 | 75.0% |
| 3 | 12.5 | 18,375,000 | 87.5% |
| 4 | 6.25 | 19,687,500 | 93.75% |
| 5 | 3.125 | 20,343,750 | 96.875% |
| 6+ | Continues halving | Approaches 21M | Approaches 100% |

The cumulative figures assume every mined block's reward is claimed. Unclaimed shares are never minted.

### Comparison to Bitcoin

| Property | Bitcoin | EVMORE contract |
|----------|---------|-----------------|
| Maximum supply | 21,000,000 BTC | 21,000,000 |
| Initial reward | 50 BTC | 50 |
| Halving interval | Every 210,000 blocks | Every 210,000 mined blocks (epochs) |
| Minimum block spacing | Targets 10 minutes via difficulty | At least 10 minutes, enforced by a timer |
| Who receives the reward | One block winner | Split equally among up to 100 submitters in the epoch |
| Admin powers | None | Owner can pause and enable bridge minting until renounced |
| Status | Running since 2009 | Experimental, local networks only |

Because an epoch can close at most once every 10 minutes, each era lasts at least about 4 years, and issuance is capped at about 144 mined blocks (7,200 tokens) per day in era 1.

## Epochs

Mining is organised into epochs:

1. During an epoch, miners call `submitProof` (or `submitProofBatch` for up to 10 solutions) with KeccakCollision solutions. Each valid submitter is recorded, up to 100 per epoch.
2. When a submission arrives at least 10 minutes (`TARGET_BLOCK_TIME`) after the last epoch closed, the contract closes the epoch: it records the reward for the current era, increments `blocksMined`, generates a new challenge and may adjust difficulty.
3. After the epoch has closed, each recorded submitter calls `claimReward(epoch)` to mint their share.

### Reward Claiming

The epoch's reward is divided equally among its recorded submitters; any remainder goes one unit each to the first submitters. Each address can claim once per epoch, and `claimReward` has a reentrancy lock.

Splitting equally per address means one miner using many addresses receives a larger share. This Sybil problem is tracked in [#3](https://github.com/cryptuon/evmore/issues/3).

### Replay Protection, and What It Does Not Prevent

The contract records the hash of every used solution globally, so the same solution cannot be submitted twice by anyone. That stops replays after the fact. It does not stop front-running: a pending proof is not bound to its submitter, so someone who sees it in the mempool can submit it first ([#1](https://github.com/cryptuon/evmore/issues/1)).

## Difficulty Adjustment, as It Actually Behaves

KeccakCollision difficulty is the number of low bits that four hashes must share. It starts at 8 bits.

The contract contains two adjustment paths:

- **A Bitcoin-style retarget** every 2,016 mined blocks, clamped to 4x up or down, that compares actual time with the expected 2,016 x 10 minutes.
- **A congestion adjustment** in between, based on recent submission rates.

In practice, epochs can never close faster than every 10 minutes, so the retarget can only see "slower than expected" and can only lower difficulty. Issuance is therefore limited by the 10-minute timer, not by proof of work. Making difficulty able to rise is tracked in [#4](https://github.com/cryptuon/evmore/issues/4). The real cost of the algorithm on CPUs and GPUs has not been benchmarked yet ([#6](https://github.com/cryptuon/evmore/issues/6)).

## No Treasury, No Sale, No Allocation

The contracts have no treasury, no fee mechanism and no sale. There is no premine and no team, investor or foundation allocation. Earlier drafts of the staged-deployment design described treasury thresholds for opening bridges; those were never part of the token contract and have been dropped. The bridge contracts in `contracts/bridges/` are a design only, not deployed ([#34](https://github.com/cryptuon/evmore/issues/34)).

## Deployment Path

The roadmap is about fixing the design before any public deployment:

- **M0.5:** fix the issues above (#1 to #6).
- **M1:** a verifiable launch on a public L2 testnet with verified source ([#25](https://github.com/cryptuon/evmore/issues/25)).

Anything beyond testnet would need community consensus. On Ethereum L1, every proof submission and claim costs gas, which makes contract mining largely impractical there; the roadmap discusses cheaper L2s instead.

## How the Design Compares

| Feature | Bitcoin | Typical token launch | EVMORE contract |
|---------|---------|---------------------|-----------------|
| Max supply | 21M | Varies | 21M |
| Premine | None | Common | None |
| Distribution | Mining | Sale, airdrop or mix | Mining, plus owner-enabled bridge mint until renounced |
| Halving | Yes | Rare | Yes |
| Working difficulty adjustment | Yes | N/A | Not yet (#4) |
| Admin powers | None | Common | Yes, until renounced (#2) |
| Audit | Many years of review | Varies | None yet |

## Conclusion

EVMORE's contract copies Bitcoin's supply numbers into a Vyper ERC-20: a 21 million cap, a 50-token reward and a halving every 210,000 mined blocks. The cap and halving are simple and readable in the source. The parts that make a fair launch credible are still open: owner powers, front-running, Sybil-resistant rewards and a difficulty that can rise.

That is why EVMORE is a research project and its token is a testnet demo with no value. If you want to study or improve the design, the code and the open issues are on [GitHub](https://github.com/cryptuon/evmore).
