# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

No version has been tagged yet. This section describes the project as it stands:
experimental and unaudited, with no official mainnet deployment.

### Added

- 21M-cap ERC-20 in Vyper whose supply is mined with on-chain-verified
  KeccakCollision proof of work, with halving and epoch-based reward splitting.
- Mining and deployment scripts, and a dashboard (`backend/`, `frontend/`).
- CI for the contracts and docs.

### Changed

- README, ROADMAP and docs no longer make claims the contracts don't back,
  including the memory-hard / ASIC-resistance wording.
- Hardhat and Vyper run on the Cancun EVM.

### Fixed

- Frontend uses the correct local contract addresses; dead testnets removed (#26).
- Tests that asserted behaviour the contract does not have.
- Python dependencies are declared under `[project]` in `pyproject.toml`.

[Unreleased]: https://github.com/cryptuon/evmore/commits/main
