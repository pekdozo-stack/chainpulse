"""Price service using DeFiLlama."""

import logging
import httpx

logger = logging.getLogger("chainpulse.pricing")


class PriceService:
    """Fetch token prices from DeFiLlama."""

    DEFI_LLAMA_URL = "https://coins.llama.fi/prices/current"

    # Token IDs for DeFiLlama
    TOKEN_MAP = {
        "ETH": "coingecko:ethereum",
        "SOL": "coingecko:solana",
        "POL": "coingecko:matic-network",
        "USDC": "coingecko:usd-coin",
        "USDT": "coingecko:tether",
    }

    async def get_prices(self, symbols: list[str]) -> dict[str, float]:
        """Get USD prices for a list of token symbols."""
        coins = []
        for sym in symbols:
            coin_id = self.TOKEN_MAP.get(sym.upper())
            if coin_id:
                coins.append(coin_id)

        if not coins:
            return {}

        try:
            async with httpx.AsyncClient() as client:
                resp = await client.get(
                    self.DEFI_LLAMA_URL,
                    params={"coins": ",".join(coins)},
                    timeout=10,
                )
                data = resp.json()
                prices = {}
                for sym in symbols:
                    coin_id = self.TOKEN_MAP.get(sym.upper())
                    if coin_id and coin_id in data.get("coins", {}):
                        prices[sym.upper()] = data["coins"][coin_id]["price"]
                return prices
        except Exception as e:
            logger.error("Price fetch failed: %s", e)
            return {}

    async def valuate(self, chain_data: dict) -> dict:
        """Calculate USD value for all wallets."""
        # Collect all native symbols
        symbols = set()
        for chain_name, data in chain_data.items():
            if isinstance(data, dict) and "wallets" in data:
                for wallet_data in data["wallets"].values():
                    if isinstance(wallet_data, dict):
                        sym = wallet_data.get("native_symbol", "ETH")
                        symbols.add(sym)

        prices = await self.get_prices(list(symbols))

        # Calculate values
        portfolio = {"total_usd": 0, "chains": {}}
        for chain_name, data in chain_data.items():
            if isinstance(data, dict) and "wallets" in data:
                chain_total = 0
                for wallet, wallet_data in data["wallets"].items():
                    if isinstance(wallet_data, dict):
                        balance = wallet_data.get("native_balance", 0)
                        symbol = wallet_data.get("native_symbol", "ETH")
                        price = prices.get(symbol, 0)
                        usd_value = balance * price
                        chain_total += usd_value

                portfolio["chains"][chain_name] = {
                    "usd_value": chain_total,
                    "symbol": list(data["wallets"].values())[0].get("native_symbol", "ETH") if data["wallets"] else "ETH",
                }
                portfolio["total_usd"] += chain_total

        return portfolio
