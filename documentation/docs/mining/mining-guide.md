# Mining Guide

How EVMORE mining works today, and how to try it on a local development network.

!!! warning "Testnet research demo, no value"
    EVMORE is experimental research software with no third-party audit. The token is a testnet demo: it is not deployed to mainnet, it has no value, and nobody should expect to receive it. Today the contracts run only on a local development network; a public L2 testnet is planned ([#25](https://github.com/cryptuon/evmore/issues/25)). Mining produces test tokens and nothing else. Any mainnet deployment would happen only by community consensus.

## What is Mining?

In EVMORE, mining is the only way new tokens are created. A miner solves a computational puzzle off-chain, submits the solution to the token contract, and the contract's on-chain verifier decides whether it is valid. There is no premine, presale or team allocation, so the point of mining is to study a **distribution rule anyone can verify**: every token in existence traces back to a checked proof of work (subject to the owner powers described below).

## How EVMORE Mining Works

### The KeccakCollision Algorithm

EVMORE uses an algorithm called KeccakCollision (details in [Mining Algorithm](mining-algorithm.md)):

1. **Challenge**: The token contract holds the current challenge (derived from blockchain data)
2. **Search**: Miners look for 4 values whose hashes with the challenge share the same low bits
3. **Submit**: Valid solutions are submitted to the contract (`submitProof` or `submitProofBatch`)
4. **Claim**: When the epoch closes, contributing miners call `claimReward(epoch)` and the contract mints their share of the block reward

### Why KeccakCollision is Different

| Feature | Traditional Mining | EVMORE Mining |
|---------|-------------------|---------------|
| Hash type | Find leading zeros | Find collision patterns |
| Hardware | ASIC-dominated (Bitcoin) | A CPU is enough at today's difficulty |
| Memory | Low requirements | Low at current difficulty (not yet benchmarked, #6) |
| Verification | Done by every node | Done by an on-chain smart contract |

### Hardware notes

KeccakCollision's real cost has not been benchmarked yet, and there is no analysis showing it is memory-hard or ASIC-resistant ([#6](https://github.com/cryptuon/evmore/issues/6)). At the launch difficulty (8 bits) a CPU finds a solution in a few hundred hashes, so any machine that can run the development tools can mine on a local network. Difficulty retargeting can currently only fall ([#4](https://github.com/cryptuon/evmore/issues/4)), so issuance is limited by the 10-minute timer rather than by hash power.

## Requirements

| Component | Requirement |
|-----------|-------------|
| CPU | Any modern x86-64 or ARM CPU |
| RAM | 4 GB is plenty for the reference scripts |
| Software | Python with [uv](https://docs.astral.sh/uv/), Node.js (for the Hardhat local node), Git |
| OS | Linux, macOS or Windows (WSL recommended) |

No GPU, special power supply or dedicated rig is needed. The optional CUDA path in `scripts/mining/optimized_miner.py` is experimental and gives no meaningful advantage at today's difficulty.

## Getting Started (local network)

### Step 1: Install the tools

```bash
# Clone the EVMORE repository
git clone https://github.com/cryptuon/evmore
cd evmore

# Install Python and Hardhat dependencies
uv sync
npm ci
```

### Step 2: Start a local node

```bash
npx hardhat node
```

Leave it running in its own terminal. It provides funded test accounts. Never use a key that holds real funds.

### Step 3: Run the end-to-end mining demo

```bash
uv run python scripts/demo_mining.py
```

The demo deploys the verifier and token to the local node, generates a solution with `scripts/generate_mining_solution.py`, submits it with `submitProof`, waits for the epoch to close and calls `claimReward`. The tokens it mints exist only on your local node.

### Other scripts

- `scripts/mining/optimized_miner.py` benchmarks the multi-threaded solver against a sample challenge. It does not connect to a contract.
- `scripts/mining/mining_pool.py` is a prototype pool server. Its share validation is broken ([#16](https://github.com/cryptuon/evmore/issues/16)), so do not rely on it.
- A reference miner that mines and claims against a deployed token is planned ([#18](https://github.com/cryptuon/evmore/issues/18)).

!!! danger "Do not point scripts at mainnet"
    `scripts/deploy_stage1.py` and `scripts/deploy_stage2.py` target mainnet and must not be run ([#7](https://github.com/cryptuon/evmore/issues/7)). Use the local network or, once it exists, the public testnet.

## How rewards are split

Each epoch records up to 100 submitters. When the next epoch starts, the block reward for the era (`INITIAL_REWARD >> epoch`, starting at 50 test tokens and halving every 210,000 blocks) is split **equally per address**, not per proof. This is a known design issue: splitting work across many addresses earns a larger share ([#3](https://github.com/cryptuon/evmore/issues/3)). A pending proof is also not yet bound to the submitter, so it can be front-run ([#1](https://github.com/cryptuon/evmore/issues/1)). Both are being fixed before any public deployment.

## Solo Mining vs Pool Mining

Today only solo mining on a local network is practical. Pool mining is a design topic, not a working feature:

- **Solo**: one address submits proofs and claims its share. This is what `demo_mining.py` does.
- **Pool**: a pool would hand out lower-difficulty shares and submit full solutions on behalf of its members. The prototype in `scripts/mining/mining_pool.py` does not validate shares correctly yet (#16), and the per-address reward rule (#3) changes how a pool would need to work.

## Costs to keep in mind

Submitting a proof and claiming a reward are on-chain transactions that cost gas. On a local network gas is paid in free test ETH. On Ethereum L1 the gas cost would dominate everything else, which is why the roadmap targets a low-cost L2 testnet first (see [ROADMAP.md](https://github.com/cryptuon/evmore/blob/main/ROADMAP.md)). This is an engineering constraint, not a statement that the token is worth anything: it is a test token with no value.

## Optimization Tips

These matter only if you are benchmarking the solver (#6):

1. **Match worker count to cores**: set `cpu_threads` in `MiningConfig`
2. **Avoid other heavy workloads** while you measure
3. **Record the commit, difficulty, CPU model and median hash count** when you report a benchmark

## Troubleshooting

### No Solutions Found

**Possible causes:**
- Difficulty set higher than intended in the script
- The challenge changed (a new epoch started) while you were searching

**Solutions:**
1. Re-read the current challenge and difficulty from the contract
2. Check the difficulty argument passed to the solver

### Transaction Failures

**Possible causes:**
- The local node is not running, or the script points at the wrong network
- The solution was already submitted (global replay protection)
- The solution does not match the current challenge or difficulty
- The contract is paused by the owner

**Solutions:**
1. Confirm `npx hardhat node` is running
2. Generate a fresh solution for the current challenge
3. Check the revert reason in the transaction output

See also [Troubleshooting](../getting-started/troubleshooting.md).

## Advanced Topics

### Owner powers

Until ownership is renounced, the deployer can pause the contract (which blocks transfers, proof submission and claims), point the bridge hooks at any address and switch on bridge minting, which can mint up to the cap without mining ([#2](https://github.com/cryptuon/evmore/issues/2)). Fair launch only holds once these powers are removed. See [Owner powers](https://github.com/cryptuon/evmore#owner-powers) in the README.

### Benchmarking KeccakCollision

A real cost benchmark is open work ([#6](https://github.com/cryptuon/evmore/issues/6)). Contributions that measure hash counts, memory and time at several difficulties are welcome.

## Resources

### Project Resources
- [Mining Algorithm](mining-algorithm.md)
- [Mining Pool Prototype](https://github.com/cryptuon/evmore/blob/main/scripts/mining/mining_pool.py) (share validation broken, #16)
- [Optimized Miner](https://github.com/cryptuon/evmore/blob/main/scripts/mining/optimized_miner.py)
- [Solution Generator](https://github.com/cryptuon/evmore/blob/main/scripts/generate_mining_solution.py)

### Community
- [GitHub Discussions](https://github.com/cryptuon/evmore/discussions)
- [Open issues](https://github.com/cryptuon/evmore/issues)

## Summary

### Quick Start Checklist

- [ ] Install uv, Node.js and the repository dependencies
- [ ] Start `npx hardhat node`
- [ ] Run `uv run python scripts/demo_mining.py`
- [ ] Read the open design issues (#1, #3, #4, #6)

### Key Takeaways

1. **EVMORE is a testnet research demo** - the token has no value and is not on mainnet
2. **Difficulty is low today** - a CPU is enough at the current 8-bit difficulty (#4, #6)
3. **Mining runs locally for now** - a public L2 testnet is planned (#25)
4. **Pool mining does not work yet** - share validation is broken (#16)
5. **Mainnet only by community consensus** - nothing is scheduled
