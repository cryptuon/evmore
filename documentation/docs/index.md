# EVMORE Documentation

EVMORE is an experimental 21-million-cap ERC-20 written in Vyper whose supply is issued only through proof-of-work mining, checked on-chain by the KeccakCollision verifier.

!!! warning "Token status"
    EVMORE is a testnet research demo. It is not deployed to mainnet, has no value, and nobody should expect to receive it. It is research infrastructure, not a financial product. Any mainnet deployment would happen only by community consensus.

---

## Quick Start

| Guide | Description | Time |
|-------|-------------|------|
| [What is EVMORE?](getting-started/what-is-evmore.md) | Understand the design and how EVMORE works | 10 min |
| [Quick Start](getting-started/quick-start.md) | Set up a wallet and try EVMORE on a local network | 15 min |
| [Mining Guide](mining/mining-guide.md) | Run the reference miner against a local deployment | 20 min |
| [Developer Setup](developers/getting-started.md) | Set up the development environment | 10 min |

---

## At a Glance

| Parameter | Value |
|-----------|-------|
| Max Supply | 21,000,000 EVMORE (hard cap, enforced on-chain) |
| Token Standard | ERC-20 |
| Mining Algorithm | KeccakCollision (hardness not yet analysed) |
| Block Reward | 50 EVMORE, halving every 210,000 mined blocks |
| Block Time | At least 10 minutes between epochs |
| Decimals | 18 |
| Premine | None (owner bridge powers remain until renounced, [#2](https://github.com/cryptuon/evmore/issues/2)) |
| Network | Local development networks only; public L2 testnet planned ([#25](https://github.com/cryptuon/evmore/issues/25)) |
| Audit | None yet |

---

## Documentation Sections

### Understanding the Design

- **[Token Economics](getting-started/economics.md)** -- Supply model, halving schedule and distribution rules
- **[FAQ](getting-started/faq.md)** -- Answers to common questions
- **[Glossary](getting-started/glossary.md)** -- Terminology

### For Miners

- **[Mining Guide](mining/mining-guide.md)** -- Hardware, setup, solo vs pool
- **[KeccakCollision Algorithm](mining/mining-algorithm.md)** -- How the mining puzzle and verifier work

### Architecture

- **[Architecture Overview](architecture/overview.md)** -- Smart contract architecture and interaction flows
- **[Staged Deployment](architecture/staged-deployment.md)** -- The planned staged path toward multi-chain mining (roadmap)
- **[Cross-Chain Bridge](architecture/cross-chain-bridge.md)** -- Hub-and-spoke bridge design (roadmap, not deployed)
- **[Federated Mining](architecture/federated-mining.md)** -- Stage 4 vision for multi-chain native mining (roadmap)

### For Developers

- **[Developer Getting Started](developers/getting-started.md)** -- Environment setup, compile, test, deploy
- **[Smart Contract Reference](contracts/reference.md)** -- Contract APIs, functions, and events
- **[Contributing](developers/contributing.md)** -- How to contribute to EVMORE

### Community

- **[Resources & Support](community/resources.md)** -- Channels, getting help, and contributing

---

## Need Help?

1. Check the [FAQ](getting-started/faq.md)
2. Read [Troubleshooting](getting-started/troubleshooting.md)
3. Ask in [GitHub Discussions](https://github.com/cryptuon/evmore/discussions)
4. Open an issue on [GitHub](https://github.com/cryptuon/evmore/issues)
