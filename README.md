<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset=".github/assets/banner-dark.svg">
    <img src=".github/assets/banner-light.svg" alt="EVMORE: experimental 21M-cap ERC-20 in Vyper mined via on-chain-verified proof of work" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://github.com/cryptuon/evmore/actions/workflows/ci.yml"><img src="https://github.com/cryptuon/evmore/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="License: MIT"></a>
  <a href="#status"><img src="https://img.shields.io/badge/status-experimental-orange" alt="Status: experimental"></a>
  <a href="#status"><img src="https://img.shields.io/badge/token-testnet_demo-lightgrey" alt="Token: testnet demo, no value"></a>
  <a href="https://github.com/cryptuon/evmore/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22"><img src="https://img.shields.io/github/issues/cryptuon/evmore/good%20first%20issue?label=good%20first%20issues" alt="Good first issues"></a>
  <a href="https://github.com/cryptuon/evmore/discussions"><img src="https://img.shields.io/github/discussions/cryptuon/evmore" alt="Discussions"></a>
  <a href="https://docs.vyperlang.org/"><img src="https://img.shields.io/badge/Vyper-0.4-purple" alt="Vyper 0.4"></a>
</p>

<p align="center">
  <a href="https://docs.cryptuon.com/evmore/">Docs</a> ·
  <a href="https://evmore.cryptuon.com/">Website</a> ·
  <a href="https://github.com/orgs/cryptuon/projects/1">Roadmap board</a> ·
  <a href="https://github.com/cryptuon/evmore/discussions">Discussions</a> ·
  <a href="CONTRIBUTING.md">Contributing</a> ·
  <a href="https://github.com/cryptuon/talent">Talent hub</a>
</p>

## What and why

EVMORE is an experimental 21-million-cap ERC-20 written in Vyper whose supply is issued only through proof-of-work mining: there is no premine, presale or team allocation, and a 62-line on-chain verifier (`KeccakCollisionVerifier.vy`) decides whether each submitted proof is valid. It is for people who want to study, run or fork a verifiable fair-launch token design, and for contributors interested in Vyper, smart-contract security and mechanism design. A token's distribution is the one property that cannot be patched later, so EVMORE explores whether "mined from zero, checked by bytecode" can be made practical on modern EVM chains. It is research infrastructure, **not a financial product**, and the owner keeps significant powers until ownership is renounced (see [Owner powers](#owner-powers)).

<p align="center"><img src=".github/assets/terminal.svg" alt="Terminal session: compiling the Vyper contracts and running the mining tests on a local Hardhat chain" width="860"></p>

## Status

| | |
|---|---|
| **Works** | Vyper token with integrated mining, epochs and halving; the KeccakCollision verifier; Ape + Hardhat test suite (run in CI); local deployment (`scripts/deploy_testnet.py`, `ethereum:local:test`) |
| **In progress** | Fixing the mining design before any public deployment (milestone M0.5): proofs bound to the miner ([#1](https://github.com/cryptuon/evmore/issues/1)), owner powers ([#2](https://github.com/cryptuon/evmore/issues/2)), Sybil-resistant reward rule ([#3](https://github.com/cryptuon/evmore/issues/3)), difficulty that can rise ([#4](https://github.com/cryptuon/evmore/issues/4)), genesis epoch ([#5](https://github.com/cryptuon/evmore/issues/5)), a real cost benchmark for KeccakCollision ([#6](https://github.com/cryptuon/evmore/issues/6)) |
| **Planned** | Verifiable launch on an L2 testnet with verified source (M1, [#25](https://github.com/cryptuon/evmore/issues/25)); reference miner that mines and claims against a deployed token ([#18](https://github.com/cryptuon/evmore/issues/18)); third-party audit; cross-chain bridges (roadmap only, not deployed) |

No third-party audit. Not deployed to mainnet. See [ROADMAP.md](ROADMAP.md), [Security](#security) and [Limitations](#limitations-and-honest-disclaimers).

**Token:** EVMORE is a testnet research demo. It is not deployed to mainnet, has no value, and nobody should expect to receive it. Any mainnet deployment would need community consensus.

### Owner powers

Fair launch only holds once these powers are removed or renounced ([#2](https://github.com/cryptuon/evmore/issues/2)). Until then, the deployer address (`owner` in `contracts/EvmoreToken.vy`) can:

- **Pause and unpause** (`pause`, `unpause`). While paused, `transfer`, `approve`, `transferFrom`, `submitProof`, `submitProofBatch` and `claimReward` all revert. If ownership is renounced while paused, the contract stays paused for good.
- **Point the bridge hooks at any address** (`setBridgeContract`), including its own wallet, and change it at any time.
- **Switch on bridge minting and burning** (`enableBridgeMint`, `enableBridgeBurn`). There is no function to switch them off again. Once enabled, the bridge address can **mint up to the 21M cap to anyone without mining** (`bridgeMint`) and **burn tokens from any holder's balance without their approval** (`bridgeBurn`).
- **Withdraw any ETH held by the contract** (`withdraw`). The contract has no payable function, so this is dead code in practice ([#10](https://github.com/cryptuon/evmore/issues/10)).
- **Transfer ownership** (two-step: `transferOwnership`, then `acceptOwnership` by the new owner) or **renounce it** (`renounceOwnership`).

The owner cannot change the supply cap, the block reward, the halving schedule, the difficulty or the verifier address; those are fixed at deployment or computed by the contract.

## How it works

```mermaid
flowchart LR
    subgraph Offchain["Off-chain (scripts/)"]
        Solver["generate_mining_solution.py (reference solver)"]
        Miner["mining/optimized_miner.py, mining/mining_pool.py"]
        Deploy["deploy_testnet.py (local network)"]
    end

    subgraph Contracts["contracts/"]
        Token["EvmoreToken.vy: ERC-20, epochs, halving, difficulty"]
        Verifier["KeccakCollisionVerifier.vy: verify_solution"]
        Bridge["EVMOREBridge.vy, bridges/ (roadmap, not deployed)"]
    end

    Owner(["Owner address"])

    subgraph Dashboard["Dashboard"]
        API["backend/ (Rust, axum + alloy): /api/overview, /api/price (ETH/USD only)"]
        UI["frontend/ (Vue 3 + ethers.js)"]
    end

    Solver -- "4 ascending values" --> Miner
    Miner -- "submitProof / submitProofBatch" --> Token
    Token -- "staticcall" --> Verifier
    Token -- "epoch closes: claimReward mints reward" --> Miner
    Deploy -- "deploys" --> Token
    Owner -- "pause, setBridgeContract, enableBridgeMint" --> Token
    Bridge -.->|"bridgeMint / bridgeBurn (planned)"| Token
    API -- "reads totalSupply, difficulty" --> Token
    UI -- "fetch /api" --> API
    UI -- "wallet: submitProof, claimReward" --> Token
```

1. **Submit a proof.** A miner searches off-chain for *K = 4* strictly ascending 32-byte values whose `keccak256(challenge ‖ value)` share their lowest `difficulty` bits (8 at the start), then calls `submitProof(solution)` (or `submitProofBatch` for up to 10). The token `staticcall`s the verifier and rejects any solution hash it has seen before. Up to 100 submitters are recorded per epoch.
2. **Close the epoch and claim.** The first valid submission at least 10 minutes after the last mined block closes the epoch: the era reward (`INITIAL_REWARD >> era`, halving every 210,000 mined blocks) is recorded, difficulty is retargeted and a new challenge is generated. Miners from the closed epoch call `claimReward(epoch)` to mint an equal share per address. Every mint is checked against `MAX_SUPPLY`.

Known design issues: a pending proof is not bound to the submitter and can be front-run ([#1](https://github.com/cryptuon/evmore/issues/1)); per-address reward shares favour Sybil addresses ([#3](https://github.com/cryptuon/evmore/issues/3)); difficulty can only fall, so issuance is limited by the 10-minute timer, not by proof of work ([#4](https://github.com/cryptuon/evmore/issues/4)). Full details are in [Reference](#reference).

## Features

| Feature | Status | Link |
|---|---|---|
| ERC-20 (18 decimals) with a hard 21M `MAX_SUPPLY` checked on every mint | ✅ works | [`EvmoreToken.vy`](contracts/EvmoreToken.vy) |
| On-chain KeccakCollision proof verification (62 lines) | ✅ works | [`KeccakCollisionVerifier.vy`](contracts/KeccakCollisionVerifier.vy) |
| Epoch-based rewards: 50 EVMORE, halving every 210,000 mined blocks | ✅ works | [How mining works](#how-mining-works) |
| Batch proof submission (up to 10) and global replay protection | ✅ works | [`EvmoreToken.vy`](contracts/EvmoreToken.vy) |
| Reentrancy lock on `claimReward` / `withdraw`; two-step ownership transfer | ✅ works | [Security](#security) |
| Python reference solver used by the tests | ✅ works | [`scripts/generate_mining_solution.py`](scripts/generate_mining_solution.py) |
| Ape + Hardhat test suite in CI | ✅ works | [`tests/`](tests/) |
| Difficulty retargeting that can raise difficulty | 🚧 in progress | [#4](https://github.com/cryptuon/evmore/issues/4) |
| Proofs bound to the miner's address (no front-running) | 🚧 in progress | [#1](https://github.com/cryptuon/evmore/issues/1) |
| Removal or constraint of owner mint/pause powers | 🚧 in progress | [#2](https://github.com/cryptuon/evmore/issues/2) |
| Reference miner and pool (`scripts/mining/`); pool share validation is broken | 🚧 in progress | [#16](https://github.com/cryptuon/evmore/issues/16), [#18](https://github.com/cryptuon/evmore/issues/18) |
| Rust dashboard API and Vue 3 dashboard (not built in CI) | 🚧 in progress | [`backend/`](backend/), [`frontend/`](frontend/), [#11](https://github.com/cryptuon/evmore/issues/11) |
| Public L2 testnet deployment with verified source | 📋 planned | [#25](https://github.com/cryptuon/evmore/issues/25) |
| Cross-chain bridges | 📋 planned | [`contracts/bridges/`](contracts/bridges/), [#34](https://github.com/cryptuon/evmore/issues/34) |

## Quick start

Prerequisites: Python 3.12+, [uv](https://docs.astral.sh/uv/), Node 20+ (CI uses Python 3.13 and Node 22). These are the commands [`ci.yml`](.github/workflows/ci.yml) runs:

```bash
git clone https://github.com/cryptuon/evmore
cd evmore
npm ci                       # Hardhat, the local EVM used by ape-hardhat
uv sync --locked             # vyper, eth-ape, ape-vyper, ape-hardhat

uv run --locked ape compile  # compile contracts/
uv run --locked ape test     # full test suite (starts a local Hardhat node)
uv run --locked ape test tests/test_evmore.py -k mining   # a subset

# Docs
uv run --no-sync mkdocs build --strict -f documentation/mkdocs.yml

# Deploy to a local network only (never point the deploy scripts at mainnet; see #7)
uv run python scripts/deploy_testnet.py
```

Hardhat and Vyper both target the `cancun` EVM (`ape-config.yaml`). The dashboard is not in CI ([#11](https://github.com/cryptuon/evmore/issues/11)): `cd backend && cargo build` and `cd frontend && npm ci && npm run build`.

The dashboard's `/api/price` endpoint returns only the ETH/USD price and its 24-hour change from CoinGecko. The dashboard shows it as an "ETH Price" tile. The response also has `evmore_usd` and `evmore_usd_24h_change` fields, which are always `null`. There is no EVMORE price: the token is a testnet demo with no value and is not traded anywhere.

## Project layout

```
contracts/       EvmoreToken.vy (token + mining + owner functions + dormant bridge hooks),
                 KeccakCollisionVerifier.vy, EVMOREBridge.vy and bridges/ (roadmap, not deployed)
scripts/         reference solver, mining/ (miner and pool), deploy_*.py (stage1/stage2 target mainnet: do not run, #7)
tests/           Ape/pytest tests for token, mining and security fixes
backend/         Rust (axum + alloy) dashboard API
frontend/        Vue 3 + TypeScript dashboard
documentation/   MkDocs site published at docs.cryptuon.com/evmore
docs/            internal and historical notes, some out of date (#12); outdated design, economics, launch and whitepaper drafts are in docs/archive/
website/         older copy of the marketing site (live site: cryptuon/evmore-cryptuon-com)
deployments/     local deployment records
```

## Contributing

EVMORE is a small, well-scoped codebase, which makes it a good place to learn Vyper and smart-contract security. Contributions are welcome across the contracts, the Python miner, the Rust dashboard API, the Vue frontend, documentation and security review.

- Start with an issue labelled [`good first issue`](https://github.com/cryptuon/evmore/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22) or [`help wanted`](https://github.com/cryptuon/evmore/labels/help%20wanted).
- Issues labelled [`agent-ready`](https://github.com/cryptuon/evmore/issues?q=is%3Aissue+is%3Aopen+label%3Aagent-ready) name the files involved and list "Done when" criteria.
- All open work is on the [roadmap board](https://github.com/orgs/cryptuon/projects/1); design questions go in [Discussions](https://github.com/cryptuon/evmore/discussions).
- Read [CONTRIBUTING.md](CONTRIBUTING.md) and [AGENTS.md](AGENTS.md) (commands, conventions and what not to touch).
- Looking for longer-term involvement? See the [Cryptuon talent hub](https://github.com/cryptuon/talent).

Cryptuon Research is community-driven, with no company behind it; mainnet deployments and tokens happen only by community consensus (see the [charter](https://github.com/cryptuon/.github/blob/main/CHARTER.md)).

## Contributors

Thanks to everyone who has contributed. Pick an issue labelled [`good first issue`](https://github.com/cryptuon/evmore/issues?q=is%3Aopen+label%3A%22good+first+issue%22)
or browse the [roadmap board](https://github.com/orgs/cryptuon/projects/1) to join them.

[![Contributors](https://contrib.rocks/image?repo=cryptuon/evmore)](https://github.com/cryptuon/evmore/graphs/contributors)

See the [org-wide contributors wall](https://github.com/cryptuon/.github/blob/main/CONTRIBUTORS.md).

## Research

The original design is written up in [`docs/archive/whitepaper/evmore-whitepaper.pdf`](docs/archive/whitepaper/evmore-whitepaper.pdf) ([LaTeX source](docs/archive/whitepaper/evmore-whitepaper.tex)). It is an early draft: its claims that KeccakCollision is memory-hard or ASIC-resistant have no analysis or benchmark behind them ([#6](https://github.com/cryptuon/evmore/issues/6)), and its value and price language does not reflect the project's position. Where it differs from the code or this README, the code and this README are correct.

---

## Reference

### At a glance

| Parameter | Value |
|-----------|-------|
| **Max Supply** | 21,000,000 EVMORE (hard cap, enforced on-chain) |
| **Token Standard** | ERC-20 (18 decimals) |
| **Mining Algorithm** | KeccakCollision (4-way partial Keccak-256 collision; hardness not yet analysed) |
| **Initial Block Reward** | 50 EVMORE |
| **Halving Interval** | Every 210,000 mined blocks |
| **Target Block Time** | At least 10 minutes between epochs (enforced by timestamp) |
| **Difficulty Adjustment** | Every 2,016 blocks (±4× clamp); currently it can only stay at 8 bits ([#4](https://github.com/cryptuon/evmore/issues/4)) |
| **Premine** | None, 100% mined (but see [Owner powers](#owner-powers)) |
| **ICO / Presale** | None |
| **Team / Founder Allocation** | None |
| **Verifier Contract** | `KeccakCollisionVerifier.vy`, 62 lines of Vyper |
| **License** | MIT |

### Why fair launches matter

A token's distribution is the one property that can never be patched later. If a team mints a premine, allocates a treasury, or sells an ICO, the resulting ownership concentration is baked into the ledger forever, and holders must simply *trust* the disclosed allocation tables. Fair-launch distribution replaces that trust with a rule anyone can verify:

- **Credible neutrality.** The issuance rules treat every participant identically. The only intended way in is to do the work; the owner's bridge-mint and pause powers are the exception until removed or renounced ([#2](https://github.com/cryptuon/evmore/issues/2)).
- **On-chain verifiability.** The cap (21M), the reward (50, halving every 210,000 mined blocks), and the validity of every mined unit are checked by the deployed bytecode. Read the contract, including the owner functions.
- **No insider head start.** With no premine and no team allocation, the deployer begins with the same zero balance as everyone else.

Fair-launch, mineable distribution is a **niche and honest** design, not a growth hack. It trades away the funding and coordination advantages of a premine in exchange for a distribution story that is credibly neutral and independently checkable. The [roadmap](ROADMAP.md) is candid about where it is not yet practical.

### Distribution fairness vs. common launch models

A factual comparison of *how supply enters circulation and who can verify it*, not a claim about value, adoption, or outcomes.

| Property | Premined / team-allocation token | ICO / presale token | Fair-launch mineable (EVMORE) |
|----------|----------------------------------|---------------------|-------------------------------|
| Initial insider balance | Team/treasury holds a large share at genesis | Presale buyers hold allocated share | Zero: deployer starts at 0 |
| How units are created | Minted at deploy per allocation table | Sold before/at launch, often vested | Only via valid PoW proof, minted by contract |
| Who can create new supply | Privileged mint role (unless renounced) | Issuer, per token terms | Anyone who mines a valid solution; also the owner, through the bridge hooks, until ownership is renounced ([#2](https://github.com/cryptuon/evmore/issues/2)) |
| Supply cap enforcement | Contract or off-chain policy | Varies | Hard-coded `MAX_SUPPLY`, checked on every mint |
| Verifiability of distribution | Trust disclosed tables | Trust disclosed terms | Read the on-chain verifier + mint logic |
| Barrier to participate at launch | Be an insider / early allocatee | Have capital during sale | Have compute; permissionless |
| Ongoing centralization risk | Concentrated genesis holdings | Concentrated presale holdings | Hashrate concentration (see limitations) |

Fair-launch mining does not eliminate centralization risk: it moves it from *genesis allocation* to *hashrate distribution*, which is at least observable on-chain and open to anyone with hardware.

### How mining works

EVMORE mining is a two-step, epoch-based process implemented in `EvmoreToken.vy`:

1. **Submit a proof.** A miner searches off-chain for a valid KeccakCollision solution against the current on-chain `currentChallenge` and `currentDifficulty`, then calls `submitProof(solution)` (or `submitProofBatch(...)` for up to 10 at once). The contract calls the verifier via `staticcall`, rejects the proof if invalid, and rejects any solution hash that has been used before (global replay protection). Valid submitters are recorded in the current epoch, up to 100 addresses. The solution is not bound to the submitter's address, so a pending proof can be copied from the mempool and front-run ([#1](https://github.com/cryptuon/evmore/issues/1)).
2. **Epoch transition & claim.** Once at least the target block time has elapsed since the last mined block, the next submission triggers `_transition_epoch()`: the block reward for the era (`INITIAL_REWARD >> epoch`, i.e. halving every 210,000 blocks) is recorded, difficulty is retargeted, and a fresh challenge is generated. Miners who contributed to a finished epoch call `claimReward(epoch)` to mint an equal share per address. The share does not depend on the number of proofs submitted, so splitting work across addresses earns more ([#3](https://github.com/cryptuon/evmore/issues/3)). The remainder goes deterministically to the first miners by index. Every mint is checked against `MAX_SUPPLY`.

The contract contains a Bitcoin-style adjustment every 2,016 blocks (clamped to ±4×) and a congestion adjustment. Because epochs can never be shorter than 10 minutes, the retarget can only lower difficulty. The congestion window is never filled, so that adjustment never runs. Today, issuance is limited by the 10-minute timer, not by proof of work ([#4](https://github.com/cryptuon/evmore/issues/4)).

The mining function is **KeccakCollision**, a partial-collision proof of work. Difficulty starts at 8 bits. The verifier declares an `N = 16` constant, but it is not used. At 8 bits, a simple bucket search finds a solution in about 140 hashes, and about 7,500 at 16 bits, so the puzzle is cheap. The repo has no analysis or benchmark showing it is memory-hard or ASIC-resistant ([#6](https://github.com/cryptuon/evmore/issues/6)).

#### The KeccakCollision verifier (62 lines)

The entire validity rule fits in `contracts/KeccakCollisionVerifier.vy`. Its job: parse the solution into *K = 4* ascending 32-byte values, build a difficulty mask, and confirm that `keccak256(challenge ‖ value)` matches on the masked low bits for all four values. If any check fails, the proof is rejected. This is the whole trust anchor of the mining path, small enough to audit line by line.

```python
# @version ^0.4.0
N: constant(uint256) = 16  # bits that must match at base difficulty
K: constant(uint256) = 4   # values needed for a collision

@external
@view
def verify_solution(challenge: bytes32, solution: Bytes[128], difficulty: uint256) -> bool:
    values: DynArray[bytes32, 4] = []
    for i: uint256 in range(K):
        value: bytes32 = convert(slice(solution, i * 32, 32), bytes32)
        values.append(value)
        if i > 0 and convert(values[i], uint256) <= convert(values[i-1], uint256):
            return False  # values must be strictly ascending (dedupes trivially)
    mask: uint256 = shift(1, difficulty) - 1 if difficulty <= 32 else max_value(uint256) >> (256 - difficulty)
    first_hash: uint256 = 0
    for i: uint256 in range(K):
        bits: uint256 = convert(keccak256(concat(challenge, values[i])), uint256) & mask
        if i == 0:
            first_hash = bits
        elif bits != first_hash:
            return False
    return True
```

### Tech stack

| Component | Technology |
|-----------|------------|
| Smart contracts | Vyper 0.4 (0.4.3 locked) |
| Framework | Ape + Hardhat |
| Miner (reference) | Python (`scripts/mining/`) |
| Dashboard API | Rust, axum + alloy (`backend/`) |
| Package manager | uv (Python), npm (Node) |
| Frontend | Vue 3 + TypeScript + Tailwind CSS |
| Web3 | ethers.js v6 |
| Testing | pytest via Ape |

### Smart contracts

| Contract | Lines | Purpose |
|----------|-------|---------|
| `EvmoreToken.vy` | 627 | ERC-20 token with integrated mining, halving, difficulty adjustment |
| `KeccakCollisionVerifier.vy` | 62 | On-chain mining proof verification (the validity rule) |
| `EVMOREBridge.vy` | 482 | Multi-chain hub-and-spoke bridge (roadmap) |
| `bridges/EVMOREBridgeStage2.vy` | 338 | Manual Ethereum-Polygon bridge (roadmap) |
| `bridges/wEVMOREPolygon.vy` | 236 | Wrapped EVMORE on Polygon (roadmap) |

### Roadmap and production viability

The honest challenge with a mineable ERC-20 on Ethereum L1 is that **mining and claiming rewards cost gas**: at L1 prices, the per-block transaction cost dominates everything else, which makes L1 PoW mining largely impractical. [ROADMAP.md](ROADMAP.md) treats this head-on, including a **Cheapest path to production** analysis of the cheapest viable EVM L2 (e.g. Base or Arbitrum), plus what any production launch would require first: a Vyper audit of the token contract, reference miner tooling, difficulty/retarget tuning, block-explorer source verification and a neutral owner role. Going beyond testnet at all would need community consensus. No return or price claims, just the engineering realities.

### Documentation

Full documentation is in `documentation/` (MkDocs Material), published at [docs.cryptuon.com/evmore](https://docs.cryptuon.com/evmore/).

| Section | Description |
|---------|-------------|
| [What is EVMORE?](documentation/docs/getting-started/what-is-evmore.md) | Introduction for newcomers |
| [Quick Start](documentation/docs/getting-started/quick-start.md) | Wallet setup and first steps |
| [Token Economics](documentation/docs/getting-started/economics.md) | Supply model, halving, distribution |
| [Mining Guide](documentation/docs/mining/mining-guide.md) | Hardware, setup, solo vs pool |
| [KeccakCollision Algorithm](documentation/docs/mining/mining-algorithm.md) | Deep dive into the mining algorithm |
| [Architecture Overview](documentation/docs/architecture/overview.md) | Smart contract design and interaction flows |
| [Contract Reference](documentation/docs/contracts/reference.md) | Full smart contract API |
| [Developer Guide](documentation/docs/developers/getting-started.md) | Environment setup, compile, test, deploy |
| [Contributing](documentation/docs/developers/contributing.md) | How to contribute |
| [FAQ](documentation/docs/getting-started/faq.md) | Frequently asked questions |

To serve the documentation locally: `cd documentation && uv run mkdocs serve`.

### Security

EVMORE has **not** had a third-party audit. Treat it as experimental software. What exists:

- A reentrancy lock on `claimReward` and `withdraw`
- Global solution-hash uniqueness, so a solution cannot be submitted twice
- Two-step ownership transfer, plus `renounceOwnership`
- Tests under `tests/` for the token, mining and security paths, run in CI

Known open issues found in the December 2026 review:

- Proofs are not bound to the miner, so they can be front-run ([#1](https://github.com/cryptuon/evmore/issues/1))
- The owner can mint through the bridge hooks and pause transfers until ownership is renounced ([#2](https://github.com/cryptuon/evmore/issues/2); see [Owner powers](#owner-powers))
- Rewards are split per address, which favours Sybil addresses; 100 addresses can fill an epoch ([#3](https://github.com/cryptuon/evmore/issues/3))
- Difficulty cannot rise ([#4](https://github.com/cryptuon/evmore/issues/4))

Report vulnerabilities per [SECURITY.md](SECURITY.md).

### Limitations and honest disclaimers

- **Not financial advice, not an investment.** EVMORE is a research and infrastructure experiment in fair distribution and verifiable scarcity. This repository makes no claim about price, return, yield, or future value, and nothing here should be read as investment advice.
- **L1 gas makes mainnet mining impractical today.** Submitting proofs and claiming rewards are on-chain transactions; at Ethereum L1 gas prices this is often uneconomic. The realistic path is a low-cost L2; see [ROADMAP.md](ROADMAP.md).
- **No formal audit yet, and known design issues.** See [Security](#security) for the open issues.
- **Hashrate can centralize.** Fair genesis distribution does not prevent a well-resourced miner or pool from accumulating a large share of newly mined supply. This risk is observable on-chain but real.
- **Roadmap features are not shipped.** Cross-chain bridging, federated mining, and multi-chain deployment are design targets, not live functionality.

---

## License

MIT License. See [LICENSE](LICENSE) for details.

---

<p align="center">
  Part of <a href="https://www.cryptuon.com">Cryptuon Research</a>, one of <a href="https://www.cryptuon.com/projects">20 open-source blockchain-infrastructure projects</a>.<br>
  More from Cryptuon: <a href="https://zig-evm.cryptuon.com/">Zig-EVM</a> · <a href="https://tesseract.cryptuon.com/">Tesseract</a> · <a href="https://blockchain-compression.cryptuon.com/">blockchain-compression</a><br>
  Docs: <a href="https://docs.cryptuon.com/evmore/">docs.cryptuon.com/evmore</a> · Contact: <a href="mailto:contact@cryptuon.com">contact@cryptuon.com</a> · MIT licensed
</p>
