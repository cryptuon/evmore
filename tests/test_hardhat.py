def test_local_hardhat_runs_cancun(networks):
    provider = networks.provider
    assert "hardhat" in provider.web3.client_version.lower()
    block = provider.web3.eth.get_block("latest")
    assert "blobGasUsed" in block  # Introduced in Cancun.
    assert "requestsHash" not in block  # Introduced in Prague.
