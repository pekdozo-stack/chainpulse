"""Configuration management for ChainPulse."""

import os
from dataclasses import dataclass, field
from dotenv import load_dotenv

load_dotenv()


@dataclass
class ChainConfig:
    """Chain-specific configuration."""
    name: str
    rpc_url: str
    chain_id: int = 0
    explorer_url: str = ""


@dataclass
class Config:
    """Main configuration."""
    # AI Engine
    mimo_api_key: str = ""
    mimo_model: str = "mimo-v2.5-pro"
    mimo_tts_model: str = "mimo-tts"

    # Wallets
    evm_wallets: list[str] = field(default_factory=list)
    solana_wallets: list[str] = field(default_factory=list)

    # Chains
    chains: dict[str, ChainConfig] = field(default_factory=dict)

    # Delivery
    telegram_bot_token: str = ""
    telegram_chat_id: str = ""
    discord_webhook_url: str = ""
    email_recipient: str = ""

    # Polling
    poll_interval_seconds: int = 60
    gas_alert_threshold_gwei: int = 10


def load_config() -> Config:
    """Load configuration from environment."""
    evm_wallets = [
        w.strip()
        for w in os.getenv("EVM_WALLETS", "").split(",")
        if w.strip()
    ]
    solana_wallets = [
        w.strip()
        for w in os.getenv("SOLANA_WALLETS", "").split(",")
        if w.strip()
    ]

    alchemy_key = os.getenv("ALCHEMY_API_KEY", "")
    helius_key = os.getenv("HELIUS_API_KEY", "")

    chains = {
        "ethereum": ChainConfig(
            name="Ethereum",
            rpc_url=f"https://eth-mainnet.g.alchemy.com/v2/{alchemy_key}",
            chain_id=1,
            explorer_url="https://etherscan.io",
        ),
        "base": ChainConfig(
            name="Base",
            rpc_url=f"https://base-mainnet.g.alchemy.com/v2/{alchemy_key}",
            chain_id=8453,
            explorer_url="https://basescan.org",
        ),
        "arbitrum": ChainConfig(
            name="Arbitrum",
            rpc_url=f"https://arb-mainnet.g.alchemy.com/v2/{alchemy_key}",
            chain_id=42161,
            explorer_url="https://arbiscan.io",
        ),
        "optimism": ChainConfig(
            name="Optimism",
            rpc_url=f"https://opt-mainnet.g.alchemy.com/v2/{alchemy_key}",
            chain_id=10,
            explorer_url="https://optimistic.etherscan.io",
        ),
        "polygon": ChainConfig(
            name="Polygon",
            rpc_url=f"https://polygon-mainnet.g.alchemy.com/v2/{alchemy_key}",
            chain_id=137,
            explorer_url="https://polygonscan.com",
        ),
    }

    return Config(
        mimo_api_key=os.getenv("MIMO_API_KEY", ""),
        evm_wallets=evm_wallets,
        solana_wallets=solana_wallets,
        chains=chains,
        telegram_bot_token=os.getenv("TELEGRAM_BOT_TOKEN", ""),
        telegram_chat_id=os.getenv("TELEGRAM_CHAT_ID", ""),
        discord_webhook_url=os.getenv("DISCORD_WEBHOOK_URL", ""),
        email_recipient=os.getenv("EMAIL_RECIPIENT", ""),
        poll_interval_seconds=int(os.getenv("POLL_INTERVAL_SECONDS", "60")),
        gas_alert_threshold_gwei=int(os.getenv("GAS_ALERT_THRESHOLD_GWEI", "10")),
    )
