# Staged Deployment

This page describes the staged deployment model from EVMORE's original design: a single-chain launch, then bridges, then federated multi-chain mining. It is a design document, not a schedule.

!!! warning "Nothing here is scheduled"
    Today EVMORE runs only on local development networks. The next step is a public L2 testnet with verified source ([#25](https://github.com/cryptuon/evmore/issues/25)), after the mining design fixes in milestone M0.5 (#1 to #6). The token is a testnet demo with no value. Any mainnet deployment, and any later stage below, would happen only by community consensus. The original design tied stages to a "treasury" balance; the contracts have no treasury, and EVMORE has no premine or team allocation to fund one, so those triggers are not part of the plan.

---

## Stage Overview

```mermaid
graph LR
    S1["Stage 1<br/><b>Single-chain token</b><br/>Verifier + token"]
    S2["Stage 2<br/><b>Two-chain bridge</b><br/>Manual operator"]
    S3["Stage 3<br/><b>Multi-chain bridge</b><br/>Multi-sig validators"]
    S4["Stage 4<br/><b>Federated mining</b><br/>Shared challenge"]

    S1 -->|"community decision"| S2
    S2 -->|"community decision"| S3
    S3 -->|"community decision"| S4
```

---

## Stage 1: Single-chain token

**Status:** works on a local network; public L2 testnet planned (#25). The original design targeted Ethereum L1, but L1 gas makes on-chain mining impractical (see [ROADMAP.md](https://github.com/cryptuon/evmore/blob/main/ROADMAP.md)).

**What's deployed:**

- `KeccakCollisionVerifier.vy` -- Mining verification contract
- `EvmoreToken.vy` -- Token contract with integrated mining

**Capabilities:**

- ERC-20 token with mining
- Solo mining (pool share validation is broken, [#16](https://github.com/cryptuon/evmore/issues/16))
- Epoch-based reward distribution
- Difficulty adjustment (can currently only fall, [#4](https://github.com/cryptuon/evmore/issues/4))
- Bridge hooks (dormant until the owner enables them, [#2](https://github.com/cryptuon/evmore/issues/2))

**Protocol parameters:**

| Metric | Value |
|--------|-------|
| Deployment gas | ~2M gas |
| Block reward | 50 tokens, halving every 210,000 blocks |
| Target block time | 10 minutes |
| Issuance at target rate | ~7,200 tokens per day in the first era |

---

## Stage 2: Two-chain bridge

**Status:** contracts exist in `contracts/bridges/`; not deployed or audited.

**What would be deployed:**

- `EVMOREBridgeStage2.vy` -- Manual processing bridge on the main chain
- `wEVMOREPolygon.vy` -- Wrapped token on Polygon

**Capabilities:**

- Bridging between two chains (and back)
- Manual bridge operator processing
- Conservative limits for safety

**Bridge parameters (design values):**

| Parameter | Value |
|-----------|-------|
| Minimum bridge amount | 1 token |
| Maximum bridge amount | 10,000 tokens |
| Processing | Manual operator |
| Withdrawal delay | 1 hour |
| Bridge fee | 0.1% |

---

## Stage 3: Multi-chain bridge

**Status:** contract exists (`EVMOREBridge.vy`); not deployed or audited.

**What would be deployed:**

- `EVMOREBridge.vy` -- Automated multi-chain bridge with multi-sig validation

**Configured chains (design values):**

| Chain | Fee | Daily Limit |
|-------|-----|-------------|
| Polygon | 0.1% | 1,000,000 tokens |
| Arbitrum | 0.15% | 1,000,000 tokens |
| Base | 0.2% | 500,000 tokens |
| Optimism | 0.25% | 500,000 tokens |
| Avalanche | 0.3% | 250,000 tokens |

**Security design:**

- Multi-signature validation (minimum 3 validators, up to 20)
- Automated processing
- Per-user rate limiting (10% of daily limit)
- Emergency pause functionality

---

## Stage 4: Federated mining

**Status:** research design only; no contracts.

**What would be deployed:**

- Cross-chain oracle network
- Federated mining coordinator contracts on each chain

**Capabilities:**

- Mining natively on any supported chain
- Unified challenge across all chains
- Global difficulty adjustment based on combined hash rate
- Cross-chain solution uniqueness enforcement
- Proportional reward distribution across chains

```mermaid
graph TB
    ORACLE["Cross-Chain Oracle<br/>Global challenge + difficulty"]

    subgraph ChainA["Chain A"]
        A_MINE["Mining Contract"]
        A_TOKEN["EvmoreToken"]
    end

    subgraph ChainB["Chain B"]
        B_MINE["Mining Contract"]
        B_TOKEN["Wrapped token"]
    end

    subgraph ChainC["Chain C"]
        C_MINE["Mining Contract"]
        C_TOKEN["Wrapped token"]
    end

    ORACLE <-->|"Challenge sync"| A_MINE
    ORACLE <-->|"Challenge sync"| B_MINE
    ORACLE <-->|"Challenge sync"| C_MINE
    A_MINE <--> A_TOKEN
    B_MINE <--> B_TOKEN
    C_MINE <--> C_TOKEN
```

See [Federated Mining](federated-mining.md) for the open problems.

---

## Migration Process

`scripts/migration_manager.py` sketches how a stage transition would be scripted:

1. Deploy the new contracts for the target stage
2. Activate bridge hooks on the token contract (Stage 2+)
3. Verify the deployment
4. Update configuration

The script still contains the original treasury thresholds; they are not used as triggers. Activating bridge hooks is an owner power that can mint without mining ([#2](https://github.com/cryptuon/evmore/issues/2)), so it must not happen before that issue is resolved.

---

## Deployment Gas

| Stage | Gas Estimate |
|-------|-------------|
| Stage 1 | ~2M gas |
| Stage 2 | ~1.5M gas |
| Stage 3 | ~3M gas |
| Stage 4 | ~5M gas |

---

## Further Reading

- [Architecture Overview](overview.md) -- How the contracts work together
- [Cross-Chain Bridge](cross-chain-bridge.md) -- Bridge architecture details
- [Federated Mining](federated-mining.md) -- Stage 4 deep dive
- [Developer Getting Started](../developers/getting-started.md) -- Deploy locally
