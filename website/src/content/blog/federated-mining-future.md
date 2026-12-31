---
title: "Federated Mining: A Research Design for Cross-Chain Proof of Work"
description: "Federated mining would let miners submit proof-of-work solutions on several blockchains against one supply cap. This article explains the idea, the hard problems, and where EVMORE's staged design stands today: roadmap only, nothing deployed."
date: 2026-04-11
author: "Cryptuon Research contributors"
tags: [federated-mining, cross-chain, multi-chain, proof-of-work, EVMORE]
seoKeywords: ["federated mining", "cross-chain mining", "multi-chain proof of work"]
comparison: false
draft: false
---

# Federated Mining: A Research Design for Cross-Chain Proof of Work

> **Status.** EVMORE is an experimental research project. Its token is a testnet demo with no value and is not deployed to mainnet; today it runs only on local networks, and a public L2 testnet is planned ([#25](https://github.com/cryptuon/evmore/issues/25)). Everything below about bridges and federated mining is a **roadmap design**: no bridge is deployed, nothing has been audited, and any mainnet deployment would happen only by community consensus.

Cryptocurrency mining has always been bound to a single chain. Bitcoin miners mine Bitcoin. Litecoin miners mine Litecoin. If you want to mine on a different network, you switch your hardware and start over. For standalone blockchains this makes sense: mining secures the chain, so mining must happen on the chain.

But what happens when proof of work is used not for consensus but for token distribution? When mining is embedded in smart contracts on chains that are already secured by other mechanisms, the single-chain constraint is no longer a requirement. Federated mining is the idea of letting miners submit valid proof-of-work solutions on any of several blockchains, all counting toward the same token supply.

This article explains what federated mining is, the technical problems it would have to solve, and how EVMORE's staged design approaches it as a research question.

## What Is Federated Mining?

Federated mining is a model where a single token could be mined across multiple blockchains at once. Miners would choose which chain to submit solutions on based on transaction cost, speed and congestion. Whichever chain processes a solution, the minted tokens would count toward the same global supply and follow the same emission schedule.

Think of it as one mining process with several submission channels. The "work" is the same wherever it is submitted; only the chain that records it changes.

### Key Properties of Federated Mining

- **Single token, multiple chains**: the supply would be unified across all chains, with one 21 million cap rather than separate tokens per chain.
- **Miner choice**: miners would pick a submission chain for cost and convenience, not because the protocol mandates it.
- **Consistent rules**: the mining algorithm, difficulty, rewards and halving schedule would be the same on every chain.
- **Bridge-connected**: tokens recorded on one chain could be moved to another supported chain.

## Why Single-Chain Mining Is Limiting

Mining embedded in an ERC-20 contract on one chain runs into practical problems.

### Gas Cost Barriers

Every EVMORE solution must be submitted on-chain (`submitProof`) and every reward claimed on-chain (`claimReward`). On Ethereum L1 each of those transactions can cost several dollars or more depending on congestion. When recording the work costs more than the experiment can justify, L1 mining stops being practical, and the people most affected are those who can least afford the fees. This is the main reason EVMORE's roadmap targets an L2 testnet first.

### Geographic and Economic Exclusion

High transaction costs affect participants unevenly. A gas fee that is negligible for one person can be a real barrier for another. Single-chain mining on an expensive chain works against the goal of open participation that a mined distribution is meant to serve.

### Network Congestion Vulnerability

A contract that exists only on one chain depends entirely on that chain's throughput and gas market. During congestion, mining transactions compete with everything else for block space, which means delayed confirmations, failed transactions and wasted gas.

### Scalability Ceiling

A single chain can only process so many mining transactions. Spreading submissions across several networks would remove that ceiling.

## EVMORE's Staged Design

EVMORE's documentation sketches four stages that would build toward federated mining. These stages are a design, not a schedule. The contracts have no treasury, nothing funds or triggers a stage automatically, and each step beyond testnet would need community consensus.

### Stage 1: Single-Chain Foundation

The core contracts are the KeccakCollisionVerifier and the EvmoreToken contract. Today they run on local development networks only. The next planned step is a verifiable launch on an L2 testnet with verified source ([#25](https://github.com/cryptuon/evmore/issues/25)).

This stage is where the design is tested:

- **Validate the mechanics**: mining, epochs, halving and on-chain verification are exercised on test networks.
- **Fix known issues first**: proofs are not yet bound to the miner and can be front-run ([#1](https://github.com/cryptuon/evmore/issues/1)), owner powers need to be removed or renounced ([#2](https://github.com/cryptuon/evmore/issues/2)), the per-address reward split favours Sybil addresses ([#3](https://github.com/cryptuon/evmore/issues/3)), and difficulty can currently only fall ([#4](https://github.com/cryptuon/evmore/issues/4)).
- **Stand alone**: even if the project never goes further, a single-chain contract is a complete experiment in mined distribution.

### Stage 2: First Bridge

The repository contains bridge contract stubs (`EVMOREBridgeStage2`, `wEVMOREPolygon`). In this design stage, tokens could be bridged between the origin chain and Polygon, with manual processing at first. None of this is deployed. Note that bridge minting in the token contract is an owner-controlled power today, which is part of what [#2](https://github.com/cryptuon/evmore/issues/2) has to resolve.

### Stage 3: More Chains

The design adds bridges to further L2s such as Arbitrum and Base, so tokens could move between several supported chains. Again, this exists only as a design.

### Stage 4: Federated Mining

The final design stage is federated mining itself: miners could submit KeccakCollision solutions on any supported chain, with all solutions counting toward one global supply. The technical requirements are significant, which is why the design builds toward it step by step rather than attempting it at once.

## Technical Challenges of Federated Mining

Federated mining across several blockchains is hard. These are the problems any implementation would have to solve.

### Challenge 1: Unified Supply Accounting

The most critical problem is keeping one supply count across chains. If solutions can be submitted on four chains, the system must guarantee that total supply never exceeds 21 million and that halvings happen at the right thresholds.

**Possible approach**: a cross-chain messaging system that tracks total minted supply, with each chain's mining contract checking the global count before minting. This needs reliable cross-chain communication, which is why bridges come before federated mining in the design.

### Challenge 2: Cross-Chain Difficulty Adjustment

Difficulty would have to reflect mining activity across all chains, not one. Otherwise miners could exploit a chain with low difficulty.

**Possible approach**: compute difficulty from total submissions across chains within a time window, with cross-chain messages relaying submission counts. (Separately, the current single-chain retarget can only lower difficulty, see [#4](https://github.com/cryptuon/evmore/issues/4), so this would need fixing first.)

### Challenge 3: Solution Replay Prevention

A solution submitted on one chain must not be accepted on another, or a miner could collect several rewards for one piece of work.

**Possible approach**: include a chain identifier in the challenge so solutions are chain-specific. A solution computed for one chain would then be invalid on the others, without any cross-chain communication.

### Challenge 4: Challenge Synchronization

If one chain's challenge were much easier than another's, miners would concentrate there and undermine the federation.

**Possible approach**: derive challenges from a shared seed that is periodically synchronized, so difficulty and structure stay consistent across chains.

### Challenge 5: Bridge Security

Federated mining depends on bridges, and a bridge exploit could mint tokens without limit on one chain and break the supply cap. Bridges are among the most exploited components in this industry.

**Design measures in the stub contracts**:

- **Two-step ownership transfer** to prevent unauthorized configuration changes.
- **Rate limiting** on the volume that can be bridged per time period.
- **Manual processing** in the first bridge stage, allowing human review.
- **Reentrancy protection** on bridge operations.

None of these contracts has been audited.

## What Federated Mining Would Change for Miners

### Lower and More Predictable Costs

With several submission chains, a miner could pick the cheapest one at any moment. Typical transaction costs differ by orders of magnitude between chains:

| Chain | Typical Transaction Cost | Confirmation Time |
|-------|------------------------|-------------------|
| Ethereum Mainnet | $2-50+ | 12 seconds |
| Polygon | $0.01-0.10 | 2 seconds |
| Arbitrum | $0.10-1.00 | <1 second |
| Base | $0.05-0.50 | 2 seconds |

These are network fees paid in each chain's gas token. They say nothing about EVMORE, which has no value.

### Fewer Interruptions

Mining on one chain stops being practical whenever that chain's gas spikes. With several chains, a miner could switch and keep going.

### Wider Participation

When mining is confined to one expensive chain, only those who can absorb high fees participate. Low-cost submission options would open participation to more people, which is the point of a mined distribution.

## What It Would Change for the Wider Design

### Lower Barrier to Entry

People who already use Polygon, Arbitrum or Base could take part without first moving to Ethereum L1.

### Resilience

A contract on one chain has one point of failure. A multi-chain design would keep working if one chain had prolonged problems.

## Why Federated Mining Is Interesting

Federated mining is more than a feature. It is a different way to think about proof-of-work distribution.

### From Chain-Bound to Chain-Agnostic

Traditional mining ties a token to one blockchain. An ERC-20 starts on one chain but is not fundamentally bound to it. Federated mining makes that explicit.

### Fair Distribution

The purpose of mining-based distribution is to let anyone who contributes computational work take part. Expensive gas adds a financial barrier on top of the computational one. Federated mining would reduce that barrier.

### Adapting to New Chains

New L2s and scaling solutions keep appearing. A design that can add chains avoids being locked to one platform.

### Practical Decentralization

When submissions can go to several chains, no single chain's governance or technical limits can block mining.

## How Federated Mining Compares to Merge Mining

Merge mining, used by chains like Namecoin and RSK, lets miners reuse Bitcoin's hash rate. The resemblance to federated mining is superficial.

| Property | Merge Mining | Federated Mining |
|----------|-------------|-----------------|
| Purpose | Consensus security | Token distribution |
| Chains involved | One primary + parasitic chains | Multiple equal peers |
| Miner choice | Mine primary chain, get secondary for free | Choose submission chain |
| Supply management | Independent per chain | Unified across chains |
| Token identity | Different tokens per chain | Single token across chains |
| Smart contract integration | Limited | Full |

Merge mining shares security between chains. Federated mining would distribute a single token across chains.

## The Road Ahead

The staged design exists so that each step can be tested before the next:

1. A single-chain contract on a public L2 testnet, after the known mining issues are fixed.
2. Bridge infrastructure, tested and audited, if the community wants to go further.
3. Additional chains, if that proves useful.
4. Federated mining, built on the tested pieces.

At every point the project can stop at the current stage without anything breaking. There is no "big bang" launch, no schedule and no funding trigger. The infrastructure ideas here (bridges, cross-chain messaging, unified supply accounting) are open for anyone to study or reuse.

## Conclusion

Federated mining is an interesting answer to the main practical problem of mining inside smart contracts: the cost of recording the work. EVMORE's staged design lays out how one might get there, from a single-chain contract to submissions on several chains against one supply cap.

Today it is research. The token is a testnet demo with no value, the bridges are stubs, and nothing beyond local networks is deployed. If you are interested in the open problems (supply accounting, replay protection, cross-chain difficulty, bridge security), the code and issues are on [GitHub](https://github.com/cryptuon/evmore).
