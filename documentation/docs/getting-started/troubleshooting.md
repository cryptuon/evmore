# Troubleshooting Guide

Solutions to common problems when building, testing and mining EVMORE.

!!! note "Token status"
    EVMORE is a testnet research demo with no value. It is not deployed to mainnet; today it runs on local development networks, and a public L2 testnet is planned ([#25](https://github.com/cryptuon/evmore/issues/25)). There is no official EVMORE token on any public network. Any mainnet deployment would happen only by community consensus.

---

## Setup and Test Issues

### `ape test` or `ape compile` fails

**Checklist:**

1. **Check tool versions**
   ```bash
   uv --version
   python --version  # Python 3.12+
   node --version    # Node 20+
   ```

2. **Reinstall dependencies from the lock files**
   ```bash
   npm ci
   uv sync --locked
   ```

3. **Run a subset to narrow it down**
   ```bash
   uv run --locked ape test tests/test_evmore.py -k mining
   ```

4. **Read the full error output**
   - Common issues: wrong Python version, missing Node packages, an old Vyper in a global environment
   - Both Hardhat and Vyper target the `cancun` EVM (`ape-config.yaml`)

### The local Hardhat node won't start

- Another process may already be using port 8545. Stop it, or stop any Hardhat node left over from an earlier run.
- Run `npm ci` again if `node_modules/` is missing or out of date.

### The docs build fails

```bash
uv run --no-sync mkdocs build --strict -f documentation/mkdocs.yml
```

With `--strict`, a broken link or a missing page in `mkdocs.yml` fails the build. The error names the file and the link.

---

## Wallet Issues

These apply if you connect a wallet to a local Hardhat node. Use only Hardhat's public test accounts, never a wallet that holds real funds.

### I can't see EVMORE in my wallet

**Solutions:**

1. **Add EVMORE as a custom token**
   - Open MetaMask, then Import tokens, then Custom token
   - Enter the token address printed by the deploy script
   - The symbol (EVMORE) and decimals (18) should fill in automatically

2. **Check you're on the correct network**
   - A local Hardhat node uses RPC URL `http://127.0.0.1:8545` and chain ID `31337`
   - EVMORE is not on Ethereum mainnet or any public network

3. **Check the node is still running**
   - A local chain resets when the node stops, so earlier deployments and balances are gone
   - Re-deploy and re-import the new token address

### My wallet password isn't working

1. **Check caps lock** - passwords are case-sensitive
2. **Try your recovery phrase** - use "Import wallet" instead of unlocking
3. **Update your wallet software** - old versions may have bugs

### I lost my recovery phrase

**If you still have wallet access:** create a new wallet, write down the new recovery phrase and move any funds to it.

**If you've lost wallet access:** the wallet cannot be recovered. For a test account this costs nothing; for a wallet with real funds, the loss is permanent.

---

## Transaction Issues

### Transaction is stuck (pending)

On a local Hardhat node, transactions are mined immediately, so a stuck transaction usually means the node stopped or the wallet's nonce is out of sync. On a public network:

**Causes:**
- Gas price too low
- Network congestion
- Nonce issues

**Solutions:**

1. **Wait** - transactions often confirm eventually
2. **Speed up the transaction** in your wallet with a higher gas price
3. **Cancel and retry** with higher gas
4. **Reset the account** (MetaMask, Settings, Advanced) after restarting a local node, so the nonce matches the fresh chain

### Transaction failed

| Error | Meaning | Solution |
|-------|---------|----------|
| Out of gas | Gas limit too low | Increase gas limit |
| Reverted | Contract rejected it | Read the revert reason (see Mining Issues below) |
| Insufficient funds | Not enough ETH for gas | Use a funded test account |
| Nonce too low | Transaction already processed | Reset the account nonce |

**General checks:**

1. You have enough ETH for gas (test accounts on Hardhat are pre-funded)
2. The receiving address is correct
3. The contract isn't paused (`paused()` returns `false`)

### I sent to the wrong address

Blockchain transactions are irreversible. On a local network this only affects test tokens, and you can redeploy. To avoid mistakes anywhere:

- Always double-check addresses
- Send a small test amount first
- Use an address book for frequent recipients

---

## Mining Issues

The [Mining Guide](../mining/mining-guide.md) covers how mining works. These are the common failure modes.

### Mining software won't start

1. **Check dependencies**
   ```bash
   uv sync --locked
   ```
2. **Read the full error output** - common issues are missing packages and the wrong Python version
3. **Verify configuration**
   - The RPC URL points at a running node (for example `http://127.0.0.1:8545`)
   - The token address matches the current deployment

### No solutions found

At the starting difficulty of 8 bits, a solution takes about 140 hashes on average, so it should appear almost immediately ([#4](https://github.com/cryptuon/evmore/issues/4), [#6](https://github.com/cryptuon/evmore/issues/6)). If the miner finds nothing:

1. **Check the challenge and difficulty** - read `currentChallenge()` and `currentDifficulty()` from the token and confirm the miner uses the same values
2. **Check the solution format** - four 32-byte values in strictly ascending order, 128 bytes in total
3. **Check the network connection** - the RPC endpoint must respond

### Submitted solution rejected

`submitProof` reverts with one of these reasons:

| Revert reason | Cause | Fix |
|---------------|-------|-----|
| `Invalid solution` | Wrong challenge or difficulty, wrong value order, or a computation error | Re-read `currentChallenge()` and `currentDifficulty()`; the challenge changes at every epoch transition |
| `Solution already used` | That exact solution was submitted before | Generate a new solution |
| `Contract is paused` | The owner paused the contract | Wait until it is unpaused |

A pending proof is not bound to your address, so on a public network someone could copy it from the mempool and submit it first ([#1](https://github.com/cryptuon/evmore/issues/1)).

### Reward claim fails

`claimReward(epoch)` reverts with one of these reasons:

| Revert reason | Cause |
|---------------|-------|
| `Epoch not finished` | The epoch is still current. It closes when a submission arrives at least 10 minutes after the last mined block |
| `Already claimed` | This address already claimed that epoch |
| `Not a miner in epoch` | This address did not submit a valid proof in that epoch |
| `Max supply reached` | The 21M cap would be exceeded |

On a local node you can advance time instead of waiting 10 minutes; the demo script (`scripts/demo_mining.py`) shows one way.

### Mining transactions use a lot of gas

- `submitProofBatch` submits up to 10 proofs in one transaction
- On a local node gas is free; on a public testnet it is paid with free testnet ETH
- There is no measured gas benchmark yet ([#6](https://github.com/cryptuon/evmore/issues/6))

---

## Security Issues

### I think my wallet was compromised

1. **Create a new wallet**, on a clean device if possible
2. **Revoke token approvals** with [Revoke.cash](https://revoke.cash)
3. **Move any remaining funds** to the new wallet
4. **Review the transaction history** in a block explorer to find the malicious transaction

Never use a wallet that holds real funds for EVMORE testing.

### Someone offers to sell, airdrop or list EVMORE

There is no official EVMORE token on any public network, no sale and no exchange listing. Any offer to buy, sell, claim or trade EVMORE is a scam. Do not connect your wallet or send anything.

### Suspicious tokens in my wallet

- Scam tokens are often airdropped to addresses unasked
- **Do not interact with them** - interacting can trigger malicious approvals
- Hide them in your wallet if possible; they can't harm you if you leave them alone

### Phishing attempt detected

**Signs of phishing:**
- Unexpected messages asking for a recovery phrase or private key
- Websites that look slightly wrong
- Urgent requests for action
- Offers that seem too good to be true

**Protection:**
- Never share a recovery phrase
- Use the links in the [README](https://github.com/cryptuon/evmore) rather than links from messages
- Verify URLs carefully

### I found a vulnerability in the contracts

See [SECURITY.md](https://github.com/cryptuon/evmore/blob/main/SECURITY.md). By default, open a public issue with the `security` label; findings are tracked in public while the project is pre-launch. Known issues #1 to #4 need no new report.

---

## Getting More Help

### Before asking for help

1. **Search existing resources** - this guide, the [FAQ](faq.md) and [existing issues](https://github.com/cryptuon/evmore/issues)
2. **Gather information** - the exact error text, the command you ran, the commit you tested and, for on-chain problems, the transaction hash

### Where to get help

| Issue Type | Where to Ask |
|------------|--------------|
| General questions | [GitHub Discussions](https://github.com/cryptuon/evmore/discussions) |
| Bugs | [GitHub Issues](https://github.com/cryptuon/evmore/issues) |
| Security findings | [SECURITY.md](https://github.com/cryptuon/evmore/blob/main/SECURITY.md) |

### What NOT to do

- **Never share a recovery phrase or private key** - maintainers never ask for it
- **Don't trust DMs** - scammers pretend to be support
- **Don't download files from strangers** - malware risk

---

## Quick Fixes Summary

| Problem | Quick Fix |
|---------|-----------|
| Tests fail | `npm ci && uv sync --locked`, then rerun |
| Token not showing | Import the address from the current deployment |
| Wallet nonce errors after a node restart | Reset the account in the wallet |
| `Invalid solution` | Re-read the current challenge and difficulty |
| `Epoch not finished` | Wait 10 minutes or advance time on the local node |
| Someone selling EVMORE | It's a scam; there is no public token |

---

*Still having issues? Ask in [GitHub Discussions](https://github.com/cryptuon/evmore/discussions) or see [Community](../community/resources.md).*
