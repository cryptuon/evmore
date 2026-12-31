# Quick Start Guide

This guide shows what you can do with EVMORE today: build the contracts, run the test suite, deploy to a local network and mine test tokens against it.

!!! warning "Token status"
    EVMORE is a testnet research demo. It is not deployed to mainnet, has no value, and nobody should expect to receive it. Today the contracts run on a local development network; a public L2 testnet deployment is planned ([#25](https://github.com/cryptuon/evmore/issues/25)). Any mainnet deployment would happen only by community consensus. There is no third-party audit, and the deployer keeps significant owner powers until ownership is renounced ([#2](https://github.com/cryptuon/evmore/issues/2)).

## Prerequisites

- **Python 3.12+** and [uv](https://docs.astral.sh/uv/) (CI uses Python 3.13)
- **Node.js 20+** for Hardhat, the local EVM used by the tests (CI uses Node 22)
- **Git**
- About 10 minutes

You do not need a wallet, ETH or any real funds. Everything below runs on a local network with pre-funded test accounts.

## Step 1: Clone and Install

```bash
git clone https://github.com/cryptuon/evmore
cd evmore
npm ci              # Hardhat, the local EVM used by ape-hardhat
uv sync --locked    # vyper, eth-ape, ape-vyper, ape-hardhat
```

## Step 2: Compile and Test

```bash
uv run --locked ape compile   # compile contracts/
uv run --locked ape test      # full test suite (starts a local Hardhat node)
uv run --locked ape test tests/test_evmore.py -k mining   # only the mining tests
```

These are the same commands CI runs. The tests cover the token, the mining flow and the security fixes.

## Step 3: Mine Against a Local Network

The demo script runs the whole mining flow on a local Hardhat node: it deploys the verifier and the token, generates a KeccakCollision solution, submits it with `submitProof`, waits for the epoch to close and calls `claimReward`.

```bash
uv run --locked python scripts/demo_mining.py
```

At the end it prints the miner's balance, for example `Miner balance: 50.0 EVMORE`. These are test tokens on a throwaway local chain. They disappear when the node stops.

To deploy to a local network yourself:

```bash
uv run python scripts/deploy_testnet.py
```

Only use the deploy scripts against local networks. `deploy_stage1.py` and `deploy_stage2.py` target mainnet and must not be run ([#7](https://github.com/cryptuon/evmore/issues/7)).

See the [Mining Guide](../mining/mining-guide.md) for how the miner and the reward claim work.

## Step 4: Read the Contracts

The whole mining path fits in two files:

- `contracts/EvmoreToken.vy`: the ERC-20, epochs, halving, difficulty, reward claims and owner functions
- `contracts/KeccakCollisionVerifier.vy`: the 62-line proof verifier

Known design issues are tracked openly: proofs are not bound to the submitter and can be front-run ([#1](https://github.com/cryptuon/evmore/issues/1)), per-address reward shares favour Sybil addresses ([#3](https://github.com/cryptuon/evmore/issues/3)), and difficulty can only fall ([#4](https://github.com/cryptuon/evmore/issues/4)).

## Step 5: Build the Docs (Optional)

```bash
uv run --no-sync mkdocs build --strict -f documentation/mkdocs.yml
```

## Working With a Wallet (Optional)

You can point a wallet such as MetaMask at your local Hardhat node to watch transactions. Use only the test accounts that Hardhat prints, never a wallet that holds real funds.

1. Add a custom network with RPC URL `http://127.0.0.1:8545` and chain ID `31337`.
2. Import one of Hardhat's test private keys. These keys are public; anything sent to them on a real network can be taken by anyone.
3. Import the token as a custom token using the address printed by the deploy script (symbol `EVMORE`, 18 decimals).

### Wallet Safety

- **Never share a recovery phrase or private key** that controls real funds. No maintainer or support channel will ever ask for it.
- **Keep test keys and real keys separate.** Do not reuse Hardhat accounts on a public network.
- **Be wary of anything claiming to sell, airdrop or list EVMORE.** There is no official EVMORE token on any public network, so any such offer is a scam.

## Understanding Gas Fees

Every transaction on an EVM chain pays a gas fee in the chain's native currency. On a local Hardhat node, test accounts are pre-funded, so gas costs you nothing. On a public testnet, gas is paid with free testnet ETH from a faucet.

What affects gas use:

- **Transaction complexity**: a transfer uses less gas than `submitProof`, which calls the verifier
- **Batching**: `submitProofBatch` submits up to 10 proofs in one transaction
- **Network congestion**: on public networks, busier periods mean higher gas prices

The repository does not yet have a measured cost benchmark for mining transactions ([#6](https://github.com/cryptuon/evmore/issues/6)).

## Next Steps

- **[What is EVMORE?](what-is-evmore.md)** - Understand the design
- **[Mining Guide](../mining/mining-guide.md)** - Run the miner and claim test rewards
- **[Economics](economics.md)** - Supply schedule and issuance rules
- **[FAQ](faq.md)** - Common questions answered
- **[Troubleshooting](troubleshooting.md)** - Solve common problems
- **[Community](../community/resources.md)** - Connect with others

## Quick Reference

| Item | Details |
|------|---------|
| Token Name / Symbol | EVMORE |
| Decimals | 18 |
| Max Supply | 21,000,000 (hard cap in the contract) |
| Deployed networks | Local development networks only; public L2 testnet planned ([#25](https://github.com/cryptuon/evmore/issues/25)) |
| Mainnet | Not deployed; only by community consensus |
| Value | None. Testnet research demo |
| Audit | No third-party audit |
| Source | [github.com/cryptuon/evmore](https://github.com/cryptuon/evmore) |
