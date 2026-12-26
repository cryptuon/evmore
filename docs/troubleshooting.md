# Troubleshooting

This guide collects checks that help narrow down common EVMORE setup, mining and contract interaction problems before opening an issue.

## Start with the basics

- Confirm the network, contract address and account you are using. EVMORE is experimental, so do not assume a test deployment behaves like a production token.
- Check that the wallet has enough of the network currency for gas and that any pending transaction has finished before retrying.
- Record the transaction hash, block number and exact error message. Remove private keys, seed phrases and API keys from anything you share.

## A mining transaction fails or is rejected

- Verify that the proof was generated for the current challenge and the intended miner address.
- Check whether another transaction changed the challenge or supply state after the proof was found.
- Compare the difficulty and epoch shown by the app or contract reads with the values used by the miner.
- Retry on a local fork or test deployment first when you are changing miner code, so a failed experiment does not cost real gas.

## Local development problems

- Reinstall dependencies from the lock files in the repository if imports or tool versions look inconsistent.
- Confirm the Python, Node and Vyper or Ape versions required by the project configuration.
- Clear generated build artefacts only when the project instructions say it is safe, then rebuild and run the smallest relevant test.
- If a frontend value looks stale, check the configured RPC endpoint and contract address before debugging the interface.

## Reporting a problem

Include the commit you tested, the network, the command or page you used, the expected result, the actual result and a minimal set of steps to reproduce it. For a possible vulnerability, follow SECURITY.md instead of posting details in a public issue.
