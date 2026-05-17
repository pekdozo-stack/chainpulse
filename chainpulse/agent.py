"""Main ChainPulse agent loop."""

import asyncio
import logging
from datetime import datetime, timezone, timedelta

from chainpulse.config import Config
from chainpulse.chains.evm import EVMClient
from chainpulse.chains.solana import SolanaClient
from chainpulse.detectors.anomaly import AnomalyDetector
from chainpulse.delivery.telegram import TelegramDelivery
from chainpulse.delivery.voice import VoiceDelivery
from chainpulse.utils.pricing import PriceService
from chainpulse.utils.formatting import format_portfolio, format_alert

logger = logging.getLogger("chainpulse.agent")

WIB = timezone(timedelta(hours=7))


class ChainPulseAgent:
    """Autonomous multi-chain portfolio analyst."""

    def __init__(self, config: Config):
        self.config = config
        self.evm = EVMClient(config.chains, config.evm_wallets)
        self.solana = SolanaClient(config.solana_wallets)
        self.detector = AnomalyDetector(config.mimo_api_key)
        self.pricing = PriceService()
        self.telegram = TelegramDelivery(
            config.telegram_bot_token,
            config.telegram_chat_id,
        )
        self.voice = VoiceDelivery(config.mimo_api_key)
        self.last_briefing_date = None

    async def run(self):
        """Main agent loop."""
        logger.info("ChainPulse agent started at %s", datetime.now(WIB).strftime("%H:%M WIB"))

        while True:
            try:
                await self._tick()
            except Exception as e:
                logger.error("Agent tick failed: %s", e, exc_info=True)

            await asyncio.sleep(self.config.poll_interval_seconds)

    async def _tick(self):
        """Single monitoring cycle."""
        # 1. Fetch balances from all chains
        evm_data = await self.evm.fetch_all()
        sol_data = await self.solana.fetch_all()
        all_data = {**evm_data, "solana": sol_data}

        # 2. Get USD prices
        portfolio = await self.pricing.valuate(all_data)

        # 3. Run anomaly detection
        anomalies = await self.detector.scan(evm_data, sol_data)

        # 4. Check gas prices
        gas_alerts = await self.evm.check_gas_threshold(
            self.config.gas_alert_threshold_gwei
        )

        # 5. Deliver alerts immediately
        for anomaly in anomalies:
            msg = format_alert(anomaly)
            await self.telegram.send(msg)
            logger.warning("Anomaly: %s", anomaly.summary)

        for alert in gas_alerts:
            await self.telegram.send(alert)

        # 6. Daily briefing (once per day at 07:00 WIB)
        now = datetime.now(WIB)
        if now.hour == 7 and self.last_briefing_date != now.date():
            self.last_briefing_date = now.date()
            briefing = format_portfolio(portfolio, anomalies)

            # Text briefing
            await self.telegram.send(briefing)

            # Voice briefing
            voice_path = await self.voice.generate(briefing)
            if voice_path:
                await self.telegram.send_voice(voice_path)

            logger.info("Daily briefing delivered")
