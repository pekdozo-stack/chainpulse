"""EVM chain client — multi-chain wallet monitoring via Alchemy."""

import asyncio
import logging
from web3 import Web3
from chainpulse.config import ChainConfig

logger = logging.getLogger("chainpulse.evm")

# Common ERC-20 ABI (balanceOf + allowance)
ERC20_ABI = [
    {
        "constant": True,
        "inputs": [{"name": "_owner", "type": "address"}],
        "name": "balanceOf",
        "outputs": [{"name": "balance", "type": "uint256"}],
        "type": "function",
    },
    {
        "constant": True,
        "inputs": [
            {"name": "_owner", "type": "address"},
            {"name": "_spender", "type": "address"},
        ],
        "name": "allowance",
        "outputs": [{"name": "", "type": "uint256"}],
        "type": "function",
    },
]


class EVMClient:
    """Multi-chain EVM client using Alchemy RPC."""

    def __init__(self, chains: dict[str, ChainConfig], wallets: list[str]):
        self.chains = chains
        self.wallets = wallets
        self._web3_cache: dict[str, Web3] = {}

    def _get_web3(self, chain_name: str) -> Web3:
        """Get or create Web3 instance for a chain."""
        if chain_name not in self._web3_cache:
            config = self.chains[chain_name]
            self._web3_cache[chain_name] = Web3(
                Web3.HTTPProvider(config.rpc_url)
            )
        return self._web3_cache[chain_name]

    async def fetch_all(self) -> dict:
        """Fetch balances and approvals for all wallets across all chains."""
        results = {}
        for chain_name in self.chains:
            try:
                results[chain_name] = await self._fetch_chain(chain_name)
            except Exception as e:
                logger.error("Failed to fetch %s: %s", chain_name, e)
                results[chain_name] = {"error": str(e)}
        return results

    async def _fetch_chain(self, chain_name: str) -> dict:
        """Fetch wallet data from a single chain."""
        w3 = self._get_web3(chain_name)
        chain_data = {"wallets": {}}

        for wallet in self.wallets:
            try:
                balance_wei = w3.eth.get_balance(
                    Web3.to_checksum_address(wallet)
                )
                balance_eth = w3.from_wei(balance_wei, "ether")

                chain_data["wallets"][wallet] = {
                    "native_balance": float(balance_eth),
                    "native_symbol": self._get_native_symbol(chain_name),
                }
            except Exception as e:
                logger.error("Error fetching wallet %s on %s: %s", wallet[:10], chain_name, e)

        return chain_data

    async def check_gas_threshold(self, threshold_gwei: int) -> list[str]:
        """Check if any chain has gas below threshold."""
        alerts = []
        for chain_name, config in self.chains.items():
            try:
                w3 = self._get_web3(chain_name)
                gas_price = w3.from_wei(w3.eth.gas_price, "gwei")
                if float(gas_price) < threshold_gwei:
                    alerts.append(
                        f"⛽ {config.name} gas is low: {gas_price:.1f} gwei"
                    )
            except Exception:
                pass
        return alerts

    @staticmethod
    def _get_native_symbol(chain_name: str) -> str:
        symbols = {
            "ethereum": "ETH",
            "base": "ETH",
            "arbitrum": "ETH",
            "optimism": "ETH",
            "polygon": "POL",
        }
        return symbols.get(chain_name, "ETH")
