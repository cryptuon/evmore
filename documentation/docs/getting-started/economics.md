# EVMORE Supply and Issuance

How EVMORE's supply is created and capped, as implemented in `contracts/EvmoreToken.vy`.

!!! warning "Token status"
    EVMORE is a testnet research demo. It is not deployed to mainnet and has no value. This page describes issuance rules in the contract. It makes no claim about price, returns, income or future value, and nothing here is financial advice. Any mainnet deployment would happen only by community consensus.

## Design Goal

EVMORE explores whether a token can be distributed only through proof-of-work mining, with every rule checked by contract code anyone can read. The design borrows Bitcoin's shape: a fixed cap, a reward per mined block and a halving schedule. The comparison is about how supply enters circulation, not about value.

| Property | EVMORE design |
|----------|---------------|
| **Maximum supply** | 21,000,000 EVMORE, checked on every mint (`MAX_SUPPLY`) |
| **New supply** | Mining rewards that halve every 210,000 mined blocks |
| **How units are created** | A valid KeccakCollision proof, checked by the on-chain verifier |
| **Divisibility** | 18 decimal places |
| **Premine, presale, team allocation** | None |
| **Exception** | Owner bridge hooks can mint without mining until ownership is renounced ([#2](https://github.com/cryptuon/evmore/issues/2)) |

## Supply Model

### Fixed Maximum Supply

EVMORE has a hard cap of **21 million tokens**. `MAX_SUPPLY` is a constant in the contract, and every mint, including reward claims and the bridge hooks, is checked against it.

```
Maximum Supply: 21,000,000 EVMORE
Smallest Unit: 0.000000000000000001 EVMORE (18 decimals)
Total Units: 21,000,000,000,000,000,000,000,000 (21 × 10^24)
```

### Halving Schedule

An EVMORE "block" is a mining epoch in the token contract, not an Ethereum block. The reward for each mined block is `INITIAL_REWARD >> (blocksMined // 210000)`: 50 EVMORE, halving every 210,000 mined blocks. Because an epoch can close at most once every 10 minutes, one era of 210,000 blocks takes at least about 4 years of continuous mining.

```mermaid
graph LR
    E1["Era 1<br/>50 EVMORE/block<br/>10.5M cumulative"]
    E2["Era 2<br/>25 EVMORE/block<br/>15.75M cumulative"]
    E3["Era 3<br/>12.5 EVMORE/block<br/>18.375M cumulative"]
    E4["Era 4<br/>6.25 EVMORE/block<br/>19.69M cumulative"]
    E5["Era 5+<br/>Continues halving<br/>Approaches 21M"]

    E1 -->|"Halving"| E2
    E2 -->|"Halving"| E3
    E3 -->|"Halving"| E4
    E4 -->|"Halving"| E5
```

| Era | Mined blocks | Block Reward | New Supply | Cumulative Supply | % of Cap |
|-----|--------------|--------------|------------|-------------------|----------|
| 1 | 0-209,999 | 50 EVMORE | 10.5M | 10.5M | 50% |
| 2 | 210,000-419,999 | 25 EVMORE | 5.25M | 15.75M | 75% |
| 3 | 420,000-629,999 | 12.5 EVMORE | 2.625M | 18.375M | 87.5% |
| 4 | 630,000-839,999 | 6.25 EVMORE | 1.3125M | 19.6875M | 93.75% |
| 5 | 840,000-1,049,999 | 3.125 EVMORE | 656K | 20.34375M | 96.88% |
| 6 | 1,050,000-1,259,999 | 1.5625 EVMORE | 328K | 20.67M | 98.44% |
| 7 | 1,260,000-1,469,999 | 0.78125 EVMORE | 164K | 20.84M | 99.22% |
| ... | ... | continues halving | ... | approaches 21M | ~100% |

This schedule assumes every epoch is mined and claimed. Unclaimed rewards are never minted.

### Issuance Rate

At most one block is mined per 10 minutes, so issuance is capped at about 144 blocks and 7,200 EVMORE per day during era 1. The rate falls by half at each halving. Today issuance is limited by this 10-minute timer rather than by proof of work, because difficulty can only fall ([#4](https://github.com/cryptuon/evmore/issues/4)).

## Mining Rewards

New EVMORE enters circulation only through mining (apart from the owner bridge hooks noted above). On the local and test networks where EVMORE runs today, these rewards are test tokens with no value.

| Parameter | Contract value |
|-----------|----------------|
| Reward per mined block | 50 EVMORE in era 1 (`INITIAL_REWARD`) |
| Minimum time between epochs | 600 seconds (`TARGET_BLOCK_TIME`) |
| Miners recorded per epoch | Up to 100 addresses |
| Reward split | Equal share per address, remainder to the first miners by index |

The reward for an epoch is split equally among the addresses that submitted a valid proof, regardless of how many proofs each submitted. Splitting work across addresses therefore earns a larger share, a known Sybil issue ([#3](https://github.com/cryptuon/evmore/issues/3)). Proofs are not yet bound to the submitter and can be copied from the mempool ([#1](https://github.com/cryptuon/evmore/issues/1)).

### Difficulty Adjustment

The contract contains a Bitcoin-style retarget every 2,016 mined blocks, clamped to a factor of 4, and a congestion adjustment. In practice:

- Epochs can never be shorter than 10 minutes, so the retarget can only lower difficulty.
- The congestion window is never filled, so that adjustment never runs.
- Difficulty starts at 8 bits and stays there ([#4](https://github.com/cryptuon/evmore/issues/4)).

Fixing difficulty so it can rise with mining power is part of milestone M0.5.

## Fair Distribution

### No Premine

The deployer starts with the same zero balance as everyone else:

- No founder allocation
- No investor tokens
- No team reserves
- No presale or ICO

The one exception is the owner's bridge powers. Until ownership is renounced, the owner can enable bridge minting and the bridge address can mint up to the cap without mining ([#2](https://github.com/cryptuon/evmore/issues/2)). Fair launch only holds once these powers are removed or renounced.

### Where Centralization Risk Moves

Fair-launch mining does not remove centralization risk. It moves it from genesis allocation to mining power, which is at least observable on-chain. Earlier miners also face lower difficulty and larger per-block rewards, which is a property of any halving schedule.

## Security Considerations

The security of the mining path rests on two things: the verifier rejecting invalid proofs, and proofs being expensive enough to find. The first is a 62-line contract small enough to audit line by line. The second is not established yet. At 8 bits a valid solution takes about 140 hashes to find, and the repository has no analysis or benchmark of KeccakCollision's hardness ([#6](https://github.com/cryptuon/evmore/issues/6)). There is no third-party audit.

## Long-Term Behaviour

- After about 33 halvings the per-block reward rounds down to tiny amounts, and total supply approaches but never exceeds 21M.
- The contract has no transaction-fee mechanism for miners. What happens to mining incentives late in the schedule is an open design question.
- Tokens sent to unreachable addresses reduce the circulating supply but not the cap.

## Summary

| Metric | Value |
|--------|-------|
| Maximum Supply | 21,000,000 EVMORE |
| Initial Block Reward | 50 EVMORE |
| Halving Period | 210,000 mined blocks (at least about 4 years) |
| Minimum Time Between Blocks | 10 minutes |
| Decimals | 18 |
| Premine | 0 (owner bridge hooks excepted until renounced) |
| Deployment | Local networks only; not on mainnet |
| Value | None. Testnet research demo |

## Further Reading

- [What is EVMORE?](what-is-evmore.md) - Technical overview
- [Mining Guide](../mining/mining-guide.md) - Mine test tokens locally
- [FAQ](faq.md) - Common questions
- [`contracts/EvmoreToken.vy`](https://github.com/cryptuon/evmore/blob/main/contracts/EvmoreToken.vy) - The issuance rules themselves
