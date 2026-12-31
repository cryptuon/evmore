# Architecture Overview

EVMORE is built as a set of Vyper smart contracts for EVM chains, designed with a clear separation between token logic, mining verification, and cross-chain bridging. The architecture describes a staged deployment model that could expand from a single chain to federated multi-chain mining.

!!! warning "Status"
    EVMORE is experimental and has no third-party audit. Today the contracts are deployed only on local development networks; a public L2 testnet is planned ([#25](https://github.com/cryptuon/evmore/issues/25)). The token is a testnet demo with no value. The bridge contracts and later stages below are design work, not deployed, and any mainnet deployment would happen only by community consensus.

---

## System Architecture

```mermaid
graph TB
    subgraph "Application Layer"
        DAPP["Frontend dApp<br/>(Vue 3 + ethers.js)"]
        WALLET["Wallets<br/>(MetaMask, etc.)"]
    end

    subgraph "Smart Contract Layer"
        TOKEN["EvmoreToken.vy<br/>ERC-20 + Mining Logic<br/>627 lines"]
        VERIFIER["KeccakCollisionVerifier.vy<br/>PoW Verification<br/>62 lines"]
        BRIDGE["EVMOREBridge.vy<br/>Cross-Chain Hub<br/>482 lines"]
    end

    subgraph "Mining Infrastructure"
        SOLO["Solo Miners"]
        POOL["Mining Pools"]
    end

    DAPP <-->|"ethers.js"| TOKEN
    WALLET <-->|"Transactions"| TOKEN
    TOKEN <-->|"verify_solution()"| VERIFIER
    TOKEN <-->|"bridgeMint / bridgeBurn"| BRIDGE
    SOLO -->|"submitProof()"| TOKEN
    POOL -->|"submitProofBatch()"| TOKEN
```

---

## Contract Interaction Flow

The following sequence shows the complete lifecycle of mining, claiming, and bridging:

```mermaid
sequenceDiagram
    participant Miner
    participant EvmoreToken
    participant Verifier as KeccakCollisionVerifier
    participant Bridge as EVMOREBridge

    Note over Miner,Verifier: Mining Flow
    Miner->>EvmoreToken: currentChallenge()
    EvmoreToken-->>Miner: challenge (bytes32)
    Miner->>Miner: Compute collision solution off-chain
    Miner->>EvmoreToken: submitProof(solution)
    EvmoreToken->>Verifier: verify_solution(challenge, solution, difficulty)
    Verifier-->>EvmoreToken: true / false
    EvmoreToken->>EvmoreToken: Record miner in epoch, check solution uniqueness
    EvmoreToken-->>Miner: Proof accepted

    Note over Miner,Verifier: Reward Claim
    Miner->>EvmoreToken: claimReward(epoch)
    EvmoreToken->>EvmoreToken: Calculate share: epochReward / minerCount
    EvmoreToken->>EvmoreToken: _mint(miner, reward)
    EvmoreToken-->>Miner: test tokens minted

    Note over Miner,Bridge: Bridge Flow (design only, not deployed)
    Miner->>Bridge: initiateBridge(amount, targetChain)
    Bridge->>EvmoreToken: transferFrom(miner, bridge, amount)
    Bridge-->>Miner: Bridge request ID
    Note over Bridge: Validators confirm request
    Bridge->>Bridge: confirmBridgeRequest(requestId)
    Note over Bridge: After delay + confirmations
    Bridge-->>Miner: wEVMORE minted on target chain
```

---

## Core Contracts

### EvmoreToken.vy (627 lines)

The central contract combining ERC-20 functionality with integrated mining.

**Key responsibilities:**

- Full ERC-20 token implementation (transfer, approve, balanceOf, etc.)
- Mining proof submission and validation (single and batch)
- Epoch-based reward distribution, split equally per address (a known Sybil issue, [#3](https://github.com/cryptuon/evmore/issues/3))
- Difficulty adjustment every 2,016 blocks
- Halving schedule (50 -> 25 -> 12.5 tokens per block, etc.)
- Bridge hooks (dormant until the owner enables them; see [owner powers](https://github.com/cryptuon/evmore#owner-powers), [#2](https://github.com/cryptuon/evmore/issues/2))
- Pause/unpause and two-step ownership transfer

**Security features:**

- Reentrancy guards on all state-changing functions
- Global solution hash tracking to prevent replay attacks
- Maximum supply enforcement (21M hard cap)
- Two-step ownership transfer to prevent accidental loss

### KeccakCollisionVerifier.vy (62 lines)

A pure verification contract with a single view function.

- `verify_solution(challenge, solution, difficulty) -> bool`
- Parses 4 x 32-byte values from the 128-byte solution
- Verifies ascending order and matching bit patterns
- Inline mask computation, branch-optimized for difficulty <= 32
- Gas-optimized for on-chain verification

### EVMOREBridge.vy (482 lines)

Hub-and-spoke bridge design for a possible later stage. It is not deployed or audited.

**Configured chain parameters (design values):**

| Chain | Fee | Daily Limit |
|-------|-----|-------------|
| Polygon | 0.1% | 1,000,000 EVMORE |
| Arbitrum | 0.15% | 1,000,000 EVMORE |
| Base | 0.2% | 500,000 EVMORE |
| Optimism | 0.25% | 500,000 EVMORE |
| Avalanche | 0.3% | 250,000 EVMORE |

**Security model:** Multi-signature validation (min 3 validators), withdrawal delays, per-user rate limiting (10% of daily limit), and emergency pause functionality.

### Bridge Stage 2 Contracts

- **EVMOREBridgeStage2.vy** (338 lines) -- Simplified manual bridge for Ethereum-Polygon
- **wEVMOREPolygon.vy** (236 lines) -- Wrapped EVMORE token on Polygon

---

## Design Principles

1. **Security first**: Checks-effects-interactions pattern, reentrancy guards, two-step ownership
2. **Staged complexity**: Start with a single chain and add complexity only when the community decides it is needed
3. **On-chain verification**: All mining proofs verified in smart contracts, not off-chain
4. **Fair distribution**: No premine, no team allocation, 100% mined (once the owner powers in [#2](https://github.com/cryptuon/evmore/issues/2) are removed)
5. **Migration-ready**: Bridge hooks built into the token contract from day one

---

## Further Reading

- [Staged Deployment](staged-deployment.md) -- How the 4-stage architecture works
- [Cross-Chain Bridge](cross-chain-bridge.md) -- Bridge design details
- [Smart Contract Reference](../contracts/reference.md) -- Full API documentation
- [KeccakCollision Algorithm](../mining/mining-algorithm.md) -- Mining algorithm deep dive
