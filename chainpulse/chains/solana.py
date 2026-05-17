"""Solana chain client."""

import logging
import httpx

logger = logging.getLogger("chainpulse.solana")


class SolanaClient:
    """Solana wallet monitoring via Helius RPC."""

    def __init__(self, wallets: list[str], rpc_url: str = "https://api.mainnet-beta.solana.com"):
        self.wallets = wallets
        self.rpc_url = rpc_url

    async def fetch_all(self) -> dict:
        """Fetch Solana wallet data."""
        result = {"wallets": {}}
        async with httpx.AsyncClient() as client:
            for wallet in self.wallets:
                try:
                    data = await self._fetch_balance(client, wallet)
                    result["wallets"][wallet] = data
                except Exception as e:
                    logger.error("Error fetching Solana wallet %s: %s", wallet[:10], e)
        return result

    async def _fetch_balance(self, client: httpx.AsyncClient, wallet: str) -> dict:
        """Fetch SOL balance for a wallet."""
        payload = {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "getBalance",
            "params": [wallet],
        }
        resp = await client.post(self.rpc_url, json=payload, timeout=10)
        data = resp.json()
        balance_lamports = data.get("result", {}).get("value", 0)
        balance_sol = balance_lamports / 1e9

        return {
            "native_balance": balance_sol,
            "native_symbol": "SOL",
        }
