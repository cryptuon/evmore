# What is EVMORE?

> **Experimental project.** EVMORE is a testnet research demo. Its token is not deployed to mainnet, has no value, and nobody should expect to receive it. The contracts have no third-party audit and run today only on local development networks; a public L2 testnet is planned ([#25](https://github.com/cryptuon/evmore/issues/25)). Any mainnet deployment would happen only by community consensus. Older planning documents in this repository may describe a more finished state than the code supports.

EVMORE is an experimental 21-million-cap ERC-20 token, written in Vyper, whose supply is issued only through proof-of-work mining. A small on-chain verifier checks every proof, using an experimental algorithm called KeccakCollision. It is research infrastructure for studying fair-launch token distribution, not a financial product.

## The Idea: Mined From Zero, Checked by Bytecode

Gold is often used as a metaphor for supply that can only grow through real work. EVMORE borrows that idea for distribution only: new tokens should enter circulation only when someone does verifiable computational work, under rules anyone can read in the contract. The project makes no claim about value.

### Why Study Fair-Launch Distribution

A token's distribution is the one property that cannot be patched later. Common launch models have known trade-offs:
- **Premined or team-allocated tokens**: insiders hold a large share at genesis, and holders must trust the disclosed allocation tables
- **ICO or presale tokens**: early buyers hold an allocated share, often with vesting terms
- **Proof-of-stake issuance**: new supply goes to those who already hold the asset

EVMORE explores whether "mined from zero, checked by bytecode" can be practical on modern EVM chains.

## How EVMORE Works

### The KeccakCollision Algorithm

Unlike mining that looks for hashes with leading zeros, EVMORE asks miners to solve **partial-collision puzzles**:

1. The token contract holds a **challenge**, regenerated at each epoch transition
2. Miners must find **4 different values** whose hashes with the challenge share their lowest `difficulty` bits
3. These values must be submitted in strictly ascending order
4. A valid proof records the miner in the current epoch; when the epoch closes, its miners can claim an equal share of the block reward

How it compares today:

| Property | Typical PoW mining | EVMORE Mining |
|----------|-------------------|---------------|
| Hardware | Often ASIC-dominated | CPU miner provided; no GPU miner yet |
| Memory | Low requirements | Low at current difficulty (hardness not yet analysed, [#6](https://github.com/cryptuon/evmore/issues/6)) |
| Verification | By network nodes | By a 62-line smart contract |
| Fairness | Industrial advantage | Experimental; hardware claims not yet measured |

### Mining Hardware

Mining currently uses the provided CPU miner. There is no GPU miner yet, and the memory hardness of the algorithm has not been analysed (see [#6](https://github.com/cryptuon/evmore/issues/6)):

- Memory use is low at the current difficulty
- Anyone can run the provided CPU miner against a local network
- Energy use has not been measured, so no comparison with brute-force mining is made here

On the networks where EVMORE runs today, mining produces test tokens with no value.

### On-Chain Verification

Every mining solution is verified by a smart contract:
- Transparent and auditable
- No trusted third party decides which proofs are valid
- Creates a permanent, verifiable record of who mined what

Known design issues are tracked in public: proofs are not bound to the submitter and can be front-run ([#1](https://github.com/cryptuon/evmore/issues/1)), the owner keeps significant powers until ownership is renounced ([#2](https://github.com/cryptuon/evmore/issues/2)), per-address reward shares favour Sybil addresses ([#3](https://github.com/cryptuon/evmore/issues/3)), and difficulty can only fall ([#4](https://github.com/cryptuon/evmore/issues/4)).

## The Gold Metaphor, Precisely

The comparison with physical gold is about how supply is created and verified, nothing more:

| Property | Physical Gold | EVMORE design |
|----------|---------------|---------------|
| **Supply limit** | Geological | 21 million maximum, enforced by the contract |
| **New supply** | Physical extraction | Computational proof of work |
| **Verification** | Assaying | Checked by the on-chain verifier |
| **Divisibility** | Practical limits | 18 decimal places |

## EVMORE vs Bitcoin

EVMORE copies Bitcoin's supply shape, not its maturity or security:

| Property | Bitcoin | EVMORE |
|----------|---------|--------|
| **Max Supply** | 21 million | 21 million |
| **Halving Schedule** | Every 210,000 blocks | Every 210,000 mined blocks (at least about 4 years, since epochs are at least 10 minutes apart) |
| **Mining Algorithm** | SHA-256 | KeccakCollision (hardness not analysed) |
| **Status** | Running since 2009 | Experimental, not deployed to mainnet |
| **Implementation** | Its own chain | An ERC-20 contract on an EVM chain |

## Supply Schedule

### Halving Schedule

| Mined blocks | Block Reward | Cumulative Supply | % of Total |
|--------------|--------------|-------------------|------------|
| 0-209,999 | 50 EVMORE | 10,500,000 | 50% |
| 210,000-419,999 | 25 EVMORE | 15,750,000 | 75% |
| 420,000-629,999 | 12.5 EVMORE | 18,375,000 | 87.5% |
| 630,000-839,999 | 6.25 EVMORE | 19,687,500 | 93.75% |
| 840,000-1,049,999 | 3.125 EVMORE | 20,343,750 | 96.875% |
| ... | Continues halving | Approaches 21M | 100% |

### Why This Design

- **Predictable issuance**: the schedule is fixed in the contract, so anyone can compute how much can ever be minted
- **Decreasing issuance**: each halving cuts new supply in half
- **Hard cap**: every mint is checked against `MAX_SUPPLY`

See [Supply and Issuance](economics.md) for details.

## Fair Launch

EVMORE's design has no insider allocation:

- **No premine**: zero tokens exist before mining starts
- **No ICO**: no initial coin offering or token sale
- **No insider allocation**: no tokens reserved for the team or investors
- **Mined only**: new tokens are minted only for valid proofs, except through the owner's bridge hooks until ownership is renounced ([#2](https://github.com/cryptuon/evmore/issues/2))

The intent is:
- Fair distribution to early participants
- No concentration of tokens in few hands
- Genuine decentralization from day one
- Alignment between developers and community

## Use Cases

### Store of Value

Like physical gold, EVMORE serves as a long-term store of value:
- Fixed supply protects against inflation
- No counterparty risk when self-custodied
- 24/7 global liquidity
- Portable and divisible

### DeFi Collateral

EVMORE integrates with decentralized finance:
- Use as collateral for loans
- Provide liquidity in trading pools
- Earn yield through staking protocols
- Trade on decentralized exchanges

### Mining Income

Earn EVMORE through computational work:
- Use existing hardware (GPU/CPU)
- Join mining pools for steady income
- Solo mine for full block rewards
- Participate in network security

### Payments

Send value globally:
- No bank accounts required
- No international wire fees
- Settles in minutes, not days
- Works 24/7, 365 days a year

### Investment Diversification

Add digital gold to your portfolio:
- Uncorrelated with traditional assets
- Hedge against currency devaluation
- Participate in crypto ecosystem growth
- Easy to buy, sell, and transfer

## Technical Foundation

### Built on Ethereum

EVMORE targets EVM chains and is not deployed to any public network yet. A verifiable launch on an L2 testnet is the next milestone ([#25](https://github.com/cryptuon/evmore/issues/25)). On an EVM chain it can rely on:
- Established tooling (Vyper, ape, Hardhat)
- A large developer ecosystem
- Standard wallet support for testing

### ERC-20 Compatible

As an ERC-20 token, EVMORE works with any wallet or tool that supports the standard. Integrations with exchanges, lending or other DeFi protocols do not exist, and none are planned before the design issues above are fixed.

### Security Status

- Written in Vyper, a security-focused language
- Reentrancy protection on reward claims
- Two-step ownership transfer
- Solution replay prevention
- Open security findings tracked in public issues (#1 to #4)
- **No third-party audit**

## The Road Ahead

The [roadmap](https://github.com/cryptuon/evmore/blob/main/ROADMAP.md) has the details. In short:

### M0.5: Fix the Mining Design
- Bind proofs to the miner ([#1](https://github.com/cryptuon/evmore/issues/1))
- Remove or constrain owner powers ([#2](https://github.com/cryptuon/evmore/issues/2))
- Sybil-resistant rewards ([#3](https://github.com/cryptuon/evmore/issues/3)) and difficulty that can rise ([#4](https://github.com/cryptuon/evmore/issues/4))
- A real cost benchmark for KeccakCollision ([#6](https://github.com/cryptuon/evmore/issues/6))

### M1: Public Testnet
- Verifiable launch on an L2 testnet with verified source ([#25](https://github.com/cryptuon/evmore/issues/25))
- A reference miner that mines and claims against the deployed token

### Later (Roadmap Only)
- Third-party audit
- Cross-chain bridges and federated mining (designs only, not deployed)

Any mainnet deployment would happen only by community consensus. Cryptuon Research is a community-driven open-source project with no company behind it.

## Getting Started

- **[Quick Start Guide](quick-start.md)**: Build, test and mine locally
- **[Mining Guide](../mining/mining-guide.md)**: How mining works
- **[Supply and Issuance](economics.md)**: The supply schedule
- **[FAQ](faq.md)**: Common questions answered
- **[Community](../community/resources.md)**: Join the community
