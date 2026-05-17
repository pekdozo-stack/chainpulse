"""Telegram delivery."""

import logging
import httpx

logger = logging.getLogger("chainpulse.telegram")


class TelegramDelivery:
    """Send messages and voice notes via Telegram Bot API."""

    BASE_URL = "https://api.telegram.org/bot{token}"

    def __init__(self, token: str, chat_id: str):
        self.token = token
        self.chat_id = chat_id
        self.base_url = self.BASE_URL.format(token=token)

    async def send(self, text: str):
        """Send a text message."""
        if not self.token or not self.chat_id:
            logger.warning("Telegram not configured — skipping message")
            return

        async with httpx.AsyncClient() as client:
            resp = await client.post(
                f"{self.base_url}/sendMessage",
                json={
                    "chat_id": self.chat_id,
                    "text": text,
                    "parse_mode": "HTML",
                },
                timeout=10,
            )
            if resp.status_code != 200:
                logger.error("Telegram send failed: %s", resp.text)

    async def send_voice(self, file_path: str):
        """Send a voice message."""
        if not self.token or not self.chat_id:
            logger.warning("Telegram not configured — skipping voice")
            return

        async with httpx.AsyncClient() as client:
            with open(file_path, "rb") as f:
                resp = await client.post(
                    f"{self.base_url}/sendVoice",
                    data={"chat_id": self.chat_id},
                    files={"voice": f},
                    timeout=30,
                )
            if resp.status_code != 200:
                logger.error("Telegram voice send failed: %s", resp.text)
