"""ChainPulse entry point."""

import asyncio
import logging
from chainpulse.agent import ChainPulseAgent
from chainpulse.config import load_config

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger("chainpulse")


async def main():
    """Run the ChainPulse agent."""
    config = load_config()
    agent = ChainPulseAgent(config)
    logger.info("Starting ChainPulse agent...")
    await agent.run()


if __name__ == "__main__":
    asyncio.run(main())
