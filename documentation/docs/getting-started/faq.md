# Frequently Asked Questions

Answers to common questions about EVMORE, an experimental fixed-supply, proof-of-work ERC-20 written in Vyper.

!!! warning "Token status"
    EVMORE is a testnet research demo. It is not deployed to mainnet, has no value, and nobody should expect to receive it. Any mainnet deployment would happen only by community consensus.

---

## General Questions

### What is EVMORE?

EVMORE is an experimental ERC-20 token design with a 21 million cap whose supply can only be issued through proof-of-work mining. A miner submits a KeccakCollision solution, and a small on-chain Vyper verifier decides whether it is valid. The project studies whether a fair-launch, "mined from zero, checked by bytecode" distribution can be made practical on EVM chains.

### Why is gold sometimes used as a comparison?

Older material described EVMORE as "digital gold". The comparison is only about the issuance mechanism, not about value:

- **Fixed supply**: a hard cap of 21 million tokens, checked on every mint
- **Issued through work**: new tokens are minted only for valid proof-of-work solutions
- **Halving**: the block reward halves every 210,000 mined blocks

EVMORE is not a store of value or a financial product. The token has no value.

### How is EVMORE different from Bitcoin?

| Aspect | Bitcoin | EVMORE |
|--------|---------|--------|
| Supply | 21 million | 21 million cap |
| Mining | SHA-256 | KeccakCollision (hardness not yet analysed, [#6](https://github.com/cryptuon/evmore/issues/6)) |
| Form | Its own chain | ERC-20 token contract on an EVM chain |
| Status | Live network | Experimental research project, no public deployment |

### How is EVMORE different from Ethereum?

| Aspect | Ethereum | EVMORE |
|--------|----------|--------|
| Consensus | Proof-of-Stake chain | Not a chain: a token contract that issues supply for proof-of-work proofs |
| Supply | No fixed cap | 21 million cap |
| Token type | Native chain asset | ERC-20 token |
| Distribution | Validator rewards | Mining rewards, minted by the contract |

### Is EVMORE an ERC-20 token?

Yes. `EvmoreToken.vy` implements a standard ERC-20 with 18 decimals, so it works with ordinary Ethereum wallets and tooling. Today it is deployed only on local development networks.

### Was there a premine or ICO?

No. The design has no premine, no ICO or presale, no team allocation and no investor tokens. Supply is meant to come only from mining. One caveat: until ownership is renounced, the owner can switch on the bridge hooks and mint without mining ([#2](https://github.com/cryptuon/evmore/issues/2)).

### Who created EVMORE?

EVMORE is an open-source project by Cryptuon Research contributors. Cryptuon Research is community-driven and has no company behind it. The code is on [GitHub](https://github.com/cryptuon/evmore) under the MIT license.

### Can I buy EVMORE or invest in it?

No. EVMORE is not sold, listed or traded anywhere, and it has no value. The project makes no claim about price, return, yield or future value, and nothing in these docs is financial advice.

---

## Supply and Issuance

### What is the total supply of EVMORE?

The maximum supply is **21 million EVMORE**. This hard cap (`MAX_SUPPLY`) is enforced by the contract on every mint.

### How are new EVMORE created?

New tokens are created through mining. Miners submit valid proof-of-work solutions during an epoch, and after the epoch closes each contributor calls `claimReward(epoch)` to mint their share. The bridge hooks are the exception noted above ([#2](https://github.com/cryptuon/evmore/issues/2)).

### What is the block reward?

The initial reward is **50 EVMORE per mined block**. It halves every 210,000 mined blocks.

### What is the halving schedule?

Because mined blocks are at least 10 minutes apart, an era of 210,000 blocks takes at least about 4 years.

| Era | Reward per block | Cumulative supply at end of era |
|-----|------------------|---------------------------------|
| 1 | 50 EVMORE | 10.5M (50%) |
| 2 | 25 EVMORE | 15.75M (75%) |
| 3 | 12.5 EVMORE | 18.375M (87.5%) |
| 4 | 6.25 EVMORE | 19.69M (93.75%) |
| 5 | 3.125 EVMORE | 20.34M (96.88%) |

### What happens when all EVMORE is mined?

Once the cap is reached, the contract mints no more tokens. EVMORE has no protocol fee, so mining then has no reward. This is far in the future and only relevant if the design is ever deployed.

### How does difficulty adjustment work?

The contract contains a Bitcoin-style retarget every 2,016 blocks (clamped to ±4×) and a congestion adjustment. In practice, because epochs can never be shorter than 10 minutes, the retarget can only lower difficulty, and the congestion adjustment never runs. Issuance is currently limited by the 10-minute timer, not by proof of work. Fixing this is tracked in [#4](https://github.com/cryptuon/evmore/issues/4).

### Is the supply inflationary or deflationary?

The issuance schedule is disinflationary: new supply per block halves every era and stops at the cap. This describes the mechanism only. It says nothing about value, which the token does not have.

---

## Mining

### Can I mine EVMORE with my computer?

Yes, on a local development network. At the current difficulty a solution takes a few hundred Keccak hashes, which any CPU can do. There is no public deployment yet, and the claim that the algorithm resists ASICs has not been analysed ([#6](https://github.com/cryptuon/evmore/issues/6)).

### What hardware do I need to mine?

Any modern computer that can run the Python reference miner and a local Ethereum development node. The puzzle is cheap at today's difficulty, so a GPU is not needed.

### What do I get from mining?

Test tokens on whatever network you run, which today means a local devnet. They have no value. Mining is useful for studying the design, testing the contracts and improving the reference miner ([#18](https://github.com/cryptuon/evmore/issues/18)).

### Should I solo mine or join a pool?

For local testing, solo mining with the reference miner is simplest. The reference pool in `scripts/mining/` is still in progress ([#16](https://github.com/cryptuon/evmore/issues/16)).

### How long does it take to mine a block?

Epochs are at least 10 minutes apart, enforced by timestamp. Finding a valid solution at the current difficulty takes far less time than that, so the timer, not the puzzle, sets the pace ([#4](https://github.com/cryptuon/evmore/issues/4)).

### What is an "epoch" in EVMORE mining?

An epoch is a mining period. Up to 100 addresses can submit valid proofs during an epoch. When the epoch closes, each contributing address can claim an equal share of the reward. Because the share is per address rather than per proof, splitting work across addresses yields more tokens, which is a known design issue ([#3](https://github.com/cryptuon/evmore/issues/3)).

### Do I need ETH to mine?

You need the native gas token of the network you mine on, to submit proofs and claim rewards. On a local devnet the development accounts are prefunded. On Ethereum L1, gas would make mining impractical, which is why the roadmap targets a low-cost L2 testnet first ([#25](https://github.com/cryptuon/evmore/issues/25)).

---

## Wallets

### What wallets work with EVMORE?

Any Ethereum-compatible wallet that supports custom networks and custom ERC-20 tokens, for example MetaMask or Rabby, connected to your local development network.

### How do I add EVMORE to my wallet?

1. Connect your wallet to the network where you deployed the contracts
2. Find "Add Token" or "Import Token"
3. Enter the EVMORE contract address from your deployment output
4. Confirm the token details

### Should I use my everyday wallet for testing?

No. Use a separate development wallet with test accounts only, and never put a real recovery phrase or mainnet funds into a test setup.

---

## Transactions

### What are transaction fees?

Every transaction pays the network's gas fee. EVMORE adds no protocol fee. On a local devnet the prefunded accounts cover gas.

### Can I reverse a transaction?

No. Blockchain transactions are final. When testing, double-check addresses and start with small amounts.

### Can I send EVMORE to a Bitcoin address?

No. EVMORE is an ERC-20 token. It can only be sent to EVM addresses (starting with `0x`) on the network where the contract is deployed.

---

## Security

### Is EVMORE secure?

EVMORE has **not** had a third-party audit. Treat it as experimental software. What exists today:

- A reentrancy lock on `claimReward` and `withdraw`
- Global solution-hash uniqueness, so a solution cannot be submitted twice
- Two-step ownership transfer, plus `renounceOwnership`
- Tests for the token, mining and security paths, run in CI

### What are the known issues?

- Proofs are not bound to the miner, so they can be front-run ([#1](https://github.com/cryptuon/evmore/issues/1))
- The owner can mint through the bridge hooks and pause transfers until ownership is renounced ([#2](https://github.com/cryptuon/evmore/issues/2))
- Rewards are split per address, which favours Sybil addresses ([#3](https://github.com/cryptuon/evmore/issues/3))
- Difficulty cannot rise ([#4](https://github.com/cryptuon/evmore/issues/4))

### Has EVMORE been audited?

No. A third-party audit is on the roadmap and would be needed before any public deployment.

### What if there's a bug in the contract?

The contracts are not upgradeable. Bugs are fixed in the repository and a new version is deployed. Nothing is deployed publicly today.

### Can the owner move my tokens?

Until ownership is renounced, the owner has significant powers. The owner can pause transfers, and once bridge burning is enabled, the bridge address can burn tokens from any holder without approval. See [Owner powers](https://github.com/cryptuon/evmore#owner-powers) and [#2](https://github.com/cryptuon/evmore/issues/2).

---

## Technical Questions

### What blockchain is EVMORE on?

None publicly. The contracts target EVM chains and are deployed only on local development networks. A public L2 testnet deployment with verified source is planned ([#25](https://github.com/cryptuon/evmore/issues/25)). The `stage1`/`stage2` deploy scripts target mainnet and must not be run ([#7](https://github.com/cryptuon/evmore/issues/7)). Any mainnet deployment would happen only by community consensus.

### What is the contract address?

There is no official contract address. Use the address printed by your own local deployment. Treat any "official EVMORE address" shared elsewhere as a scam.

### What programming language are the contracts written in?

Vyper, a security-focused smart contract language that favours simplicity and auditability.

### Is the code open source?

Yes. All code is on GitHub under the MIT license, for review, auditing and contribution.

### What is KeccakCollision?

KeccakCollision is EVMORE's mining puzzle:

- Based on Keccak-256
- A solution is four strictly ascending 32-byte values whose `keccak256(challenge ‖ value)` match on the lowest `difficulty` bits
- Hardness (memory use, ASIC resistance) is not yet analysed, see [#6](https://github.com/cryptuon/evmore/issues/6)
- Verified on-chain by the 62-line `KeccakCollisionVerifier.vy`

### How does on-chain verification work?

When a miner submits a solution:

1. The token contract calls the verifier with `staticcall`
2. The verifier computes the four hashes
3. It checks that the masked low bits match at the current difficulty
4. If the solution is valid and has not been used before, the submitter is recorded for the epoch

This happens entirely on-chain, so anyone can check the rule.

---

## Troubleshooting

### My transaction is stuck

1. Check that your wallet is on the right network and the node is running
2. Reset the wallet's account nonce if you restarted a local devnet
3. On a busy network, retry with a higher gas price

### I can't see EVMORE in my wallet

1. Make sure the wallet is connected to the network where you deployed the contracts
2. Add EVMORE as a custom token
3. Use the contract address from your deployment output
4. Refresh your wallet

### Mining isn't finding solutions

1. Check that the miner reads the current challenge and difficulty from the contract
2. Verify the miner configuration (RPC URL, contract address, account)
3. Check whether the epoch is already full (100 addresses)

See the [Troubleshooting Guide](troubleshooting.md) for more solutions.

---

## Getting Help

### Where can I get support?

1. **Documentation**: Check these docs first
2. **FAQ**: You're here
3. **GitHub Discussions**: [questions and design discussion](https://github.com/cryptuon/evmore/discussions)
4. **GitHub Issues**: [bugs and technical problems](https://github.com/cryptuon/evmore/issues)

### How do I report a bug?

1. Check if it's already reported on GitHub
2. Create a new issue with:
   - Clear description
   - Steps to reproduce
   - Expected vs actual behavior
   - Screenshots if helpful

Report security vulnerabilities as described in [SECURITY.md](https://github.com/cryptuon/evmore/blob/main/SECURITY.md).

### How can I contribute?

- **Code**: Submit pull requests for the contracts, miner, dashboard or frontend
- **Documentation**: Improve guides
- **Security review**: Read the contracts and report findings
- **Testing**: Find and report bugs

See [Community Resources](../community/resources.md) for more ways to participate.

---

## Glossary Quick Reference

| Term | Meaning |
|------|---------|
| Block | One mined EVMORE reward period (an epoch transition) |
| Challenge | The current mining puzzle to solve |
| Difficulty | How many low hash bits must match |
| Epoch | A mining period for reward distribution |
| Gas | Fee paid for EVM transactions |
| Halving | Reduction of the block reward by 50% |
| Hashrate | Mining computation speed |
| Pool | Group of miners sharing rewards |
| Proof-of-Work | Issuance that requires computational effort |
| Wallet | Software or hardware holding keys |

For more terms, see the [Glossary](glossary.md).
