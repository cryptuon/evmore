# Glossary

Terms used in EVMORE and in general blockchain development.

!!! note "Token status"
    EVMORE is a testnet research demo. It is not deployed to mainnet and has no value. Any mainnet deployment would happen only by community consensus.

---

## A

### Address
A unique identifier (starting with 0x on EVM chains) for an account or contract. Example: `0x742d35Cc6634C0532925a3b844Bc9e7595f9b1E9`

### ASIC (Application-Specific Integrated Circuit)
Specialized hardware designed for a single purpose, like Bitcoin mining. Whether KeccakCollision resists ASICs has not been analysed ([#6](https://github.com/cryptuon/evmore/issues/6)).

---

## B

### Block
A bundle of transactions confirmed together on a blockchain. In EVMORE, a "mined block" is one reward period of the token contract (an epoch transition), at least 10 minutes apart.

### Block Explorer
A website that shows transactions, blocks and addresses on a blockchain. Etherscan is the most widely used for Ethereum.

### Block Reward
The number of new tokens minted for a mined block. In EVMORE it starts at 50 EVMORE and halves every 210,000 mined blocks. On a test network these tokens have no value.

### Blockchain
A distributed ledger that records transactions across a network of computers.

### Bridge
A protocol that moves tokens between blockchains. EVMORE's bridge contracts are on the roadmap only and are not deployed.

---

## C

### Challenge
In EVMORE mining, the puzzle that miners must solve. It is stored in the contract as `currentChallenge` and changes each epoch.

### Collision
In cryptography, when two different inputs produce the same output. EVMORE mining requires a partial collision: four values whose hashes match on the lowest `difficulty` bits.

### Consensus
The mechanism by which a blockchain network agrees on its state. EVMORE is not a chain; it is a token contract that issues supply through proof-of-work proofs on an existing EVM chain.

### Contract Address
The address where a smart contract is deployed. EVMORE has no official contract address; use the one from your own local deployment.

### Custody
Control over keys. Self-custody means you hold your own keys; custodial means a third party holds them.

---

## D

### dApp (Decentralized Application)
An application built on a blockchain that operates without central control.

### Difficulty
The number of low hash bits that must match in a KeccakCollision solution. It starts at 8 bits. Today it can only stay at that level or fall, not rise ([#4](https://github.com/cryptuon/evmore/issues/4)).

---

## E

### Epoch
In EVMORE, a mining period. Up to 100 addresses can submit proofs, and each contributor claims an equal share of the reward after the epoch closes.

### ERC-20
A technical standard for tokens on Ethereum and other EVM chains. EVMORE is an ERC-20 token.

### Ethereum
A blockchain platform that supports smart contracts. EVMORE targets EVM chains such as Ethereum and its L2s, but is deployed only on local development networks today.

### ETH (Ether)
The native asset of Ethereum, used to pay for transactions.

---

## F

### Fair Launch
A token launch with no premine, no ICO and equal opportunity for all participants. EVMORE is designed as a fair launch, but until ownership is renounced the owner can mint through the bridge hooks ([#2](https://github.com/cryptuon/evmore/issues/2)).

### Fork
A change to a blockchain's protocol. Can be "hard" (not backward compatible) or "soft" (backward compatible).

---

## G

### Gas
The unit measuring computational effort on EVM chains. Transactions pay gas fees in the chain's native asset.

### Gas Limit
The maximum amount of gas a transaction may use.

### Gas Price
The amount of the native asset paid per unit of gas.

### Genesis Block
The first block of a blockchain.

---

## H

### Halving
An event where the block reward is cut in half. EVMORE halves every 210,000 mined blocks, which takes at least about 4 years because blocks are at least 10 minutes apart.

### Hardware Wallet
A physical device that stores keys offline. Examples: Ledger, Trezor.

### Hash
The output of a cryptographic hash function: a fixed-size value derived from the input data.

### Hashrate
The speed at which a miner computes hashes, measured in hashes per second (H/s).

### Hot Wallet
A wallet connected to the internet. More convenient but less secure than offline storage.

---

## I

### ICO (Initial Coin Offering)
A fundraising method where new tokens are sold before or at launch. EVMORE has no ICO, presale or sale of any kind.

### Immutable
Cannot be changed. Blockchain transactions are immutable once confirmed.

---

## K

### Keccak
The cryptographic hash function family standardised as SHA-3. EVMORE uses Keccak-256 in its mining puzzle.

### KeccakCollision
EVMORE's mining puzzle: four strictly ascending 32-byte values whose `keccak256(challenge ‖ value)` match on the lowest `difficulty` bits, checked on-chain by `KeccakCollisionVerifier.vy`.

---

## L

### Layer 1 (L1)
The base blockchain layer, such as Ethereum. Gas on Ethereum L1 makes proof-of-work mining of an ERC-20 impractical.

### Layer 2 (L2)
Scaling networks built on top of a Layer 1. Examples: Arbitrum, Base. A public L2 testnet deployment of EVMORE is planned ([#25](https://github.com/cryptuon/evmore/issues/25)).

---

## M

### Mainnet
The production network of a blockchain, as opposed to a testnet. EVMORE is not on any mainnet. A mainnet deployment would happen only by community consensus.

### Memory-Hard
An algorithm that requires significant memory, which can make specialized hardware less effective. KeccakCollision has not been shown to be memory-hard ([#6](https://github.com/cryptuon/evmore/issues/6)).

### Mempool
The waiting area for unconfirmed transactions before they are included in a block. Pending EVMORE proofs in the mempool can currently be front-run ([#1](https://github.com/cryptuon/evmore/issues/1)).

### MetaMask
A widely used Ethereum wallet, available as a browser extension and mobile app.

### Miner
Someone who searches for valid proof-of-work solutions and submits them.

### Mining
In EVMORE, searching off-chain for a KeccakCollision solution and submitting it to the token contract, which mints test tokens as the reward.

### Mining Pool
A group of miners who combine their computing power and share rewards. EVMORE's reference pool is still in progress ([#16](https://github.com/cryptuon/evmore/issues/16)).

### Minting
Creating new tokens. In EVMORE, minting happens through `claimReward` after mining, plus the owner's bridge hooks until ownership is renounced.

---

## N

### Network
The collection of computers (nodes) running blockchain software.

### Node
A computer that participates in a blockchain network by storing and validating data.

### Nonce
A number used once. In mining, candidate values are varied to find a valid solution.

---

## O

### On-Chain
Data or logic recorded and executed directly on the blockchain.

### Oracle
A service that provides external data to smart contracts.

---

## P

### Private Key
A secret number that controls an account. Never share your private key.

### Proof-of-Stake (PoS)
A consensus mechanism where validators are chosen based on their stake.

### Proof-of-Work (PoW)
A mechanism that requires computational effort. EVMORE uses proof-of-work to decide who may mint new tokens.

### Protocol
The rules governing how a system operates.

### Public Key
A cryptographic key that can be shared publicly. An address is derived from a public key.

---

## R

### Recovery Phrase (Seed Phrase)
A series of 12-24 words that can restore a wallet. Keep it secret, and never use a real one in a test setup.

### Reentrancy
A type of smart contract vulnerability. EVMORE has a reentrancy lock on `claimReward` and `withdraw`.

### RPC (Remote Procedure Call)
A protocol for communicating with blockchain nodes.

---

## S

### Scarcity
Limited supply. EVMORE has a hard cap of 21 million tokens. A supply cap does not give a token value.

### Smart Contract
Code stored and executed on a blockchain. EVMORE is implemented as Vyper smart contracts.

### Staking
Locking up tokens in a proof-of-stake system. EVMORE has no staking.

### Supply
The total amount of a token in existence. EVMORE has a maximum supply of 21 million.

---

## T

### Testnet
A blockchain network for testing, using tokens with no value. EVMORE runs only on local development networks today.

### Token
An asset implemented by a smart contract on another blockchain. EVMORE is an ERC-20 token.

### Transaction
A state change submitted to a blockchain, such as a transfer or a mining proof.

### Transaction Fee
The cost paid to process a transaction. On EVM chains this is the gas fee.

---

## V

### Validator
In proof-of-stake systems, a participant who validates transactions.

### Vyper
A Python-like smart contract language focused on security. EVMORE's contracts are written in Vyper.

---

## W

### Wallet
Software or hardware that stores keys and signs transactions.

### Wei
The smallest unit of ETH (0.000000000000000001 ETH).

### Whitepaper
A document explaining a project's design. EVMORE's whitepaper is an early draft; where it differs from the code or the README, the code and README are correct.

### Wrapped Token
A token that represents another asset on a different blockchain. EVMORE's wrapped-token contracts are roadmap only.

---

## Numbers

### 51% Attack
An attack where someone controls more than half of a network's mining power. In EVMORE, a miner with most of the hashrate could claim most newly mined supply.

### 21 Million
The maximum supply of EVMORE tokens, the same cap as Bitcoin.

---

## Quick Reference

### Common Units

| Unit | Amount |
|------|--------|
| 1 EVMORE | 10^18 base units |
| 1 ETH | 10^18 wei |
| 1 Gwei | 10^9 wei |

### Common Abbreviations

| Abbreviation | Meaning |
|--------------|---------|
| EVM | Ethereum Virtual Machine |
| H/s | Hashes per second |
| L1 / L2 | Layer 1 / Layer 2 |
| PoS | Proof-of-Stake |
| PoW | Proof-of-Work |
| RPC | Remote Procedure Call |

---

*This glossary covers the most common terms. For technical details, see the [Developer Documentation](https://github.com/cryptuon/evmore/blob/main/docs/developers/README.md).*
