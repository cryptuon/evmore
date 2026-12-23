/** @type {import('hardhat/config').HardhatUserConfig} */
export default {
  solidity: "0.8.27",
  networks: {
    node: {
      type: "edr-simulated",
      hardfork: "cancun",
      initialBaseFeePerGas: 0,
      accounts: {
        mnemonic: "test test test test test test test test test test test junk",
        path: "m/44'/60'/0'/0",
        count: 10,
        accountsBalance: 10_000n * 10n ** 18n
      }
    },
    localhost: {
      type: "http",
      url: "http://127.0.0.1:8545",
      accounts: {
        mnemonic: "test test test test test test test test test test test junk",
        count: 10
      }
    }
  }
};
