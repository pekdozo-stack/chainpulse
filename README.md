# 🔮 ChainPulse

**AI-Powered Multi-Chain Portfolio Analyst**

An autonomous agent that monitors your crypto wallets across 5+ chains, detects anomalies, and delivers voice-first briefings — powered by [Xiaomi MiMo](https://mimo.xiaomi.com/).

![Architecture](https://img.shields.io/badge/Architecture-Agent--first-blue)
![Chains](https://img.shields.io/badge/Chains-5%2B-green)
![Model](https://img.shields.io/badge/Powered_by-MiMo_V2.5-orange)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## What It Does

ChainPulse runs 24/7 as an autonomous agent that:

- **Monitors** wallets across Ethereum, Base, Arbitrum, Optimism, Polygon, and Solana
- **Detects** unusual token approvals, suspicious transfers, and potential rug pulls
- **Analyzes** portfolio health using MiMo's reasoning engine
- **Delivers** natural-language briefings via Telegram, Discord, or email
- **Speaks** — daily voice summaries via MiMo TTS so you stay informed without opening an app

## Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    ChainPulse Agent                      │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐              │
│  │ Alchemy  │  │  Helius  │  │DeFiLlama │  Data Layer  │
│  │ (EVM x5) │  │ (Solana) │  │ (Prices) │              │
│  └────┬─────┘  └────┬─────┘  └────┬─────┘              │
│       │              │              │                    │
│       └──────────────┼──────────────┘                    │
│                      ▼                                   │
│         ┌────────────────────────┐                      │
│         │   MiMo-V2.5-Pro       │   Reasoning Engine   │
│         │   (Anomaly Detection) │                       │
│         │   (NL Generation)     │                       │
│         └───────────┬────────────┘                      │
│                     │                                    │
│         ┌───────────┼───────────┐                       │
│         ▼           ▼           ▼                       │
│    ┌─────────┐ ┌─────────┐ ┌─────────┐                 │
│    │Telegram │ │ Discord │ │  Email  │  Delivery        │
│    │+ Voice  │ │ + Embed │ │ + Digest│                  │
│    └─────────┘ └─────────┘ └─────────┘                 │
│                                                         │
│         ┌────────────────────────┐                      │
│         │   MiMo TTS             │   Voice Briefings    │
│         └────────────────────────┘                      │
└─────────────────────────────────────────────────────────┘
```

## Features

### Multi-Chain Monitoring
- **EVM Chains**: Ethereum, Base, Arbitrum, Optimism, Polygon via Alchemy RPC
- **Solana**: SPL tokens, NFT holdings, program interactions via Helius
- **Price Data**: Real-time USD pricing via DeFiLlama + CoinGecko

### Anomaly Detection
- Unusual token approvals (unlimited, to unknown contracts)
- Sudden balance drops or unexpected transfers
- Interaction with known scam contracts
- Suspicious transfer patterns

### Voice Briefings
- Daily audio portfolio summary via MiMo TTS
- Key metrics highlighted, actionable recommendations
- Listen on the go — no app needed

### Smart Alerts
- Incoming token notifications
- Low gas alerts for optimal transaction timing
- Portfolio threshold warnings
- Weekly trend analysis

## Quick Start

```bash
# Clone
git clone https://github.com/YOUR_USERNAME/chainpulse.git
cd chainpulse

# Install
pip install -r requirements.txt

# Configure
cp .env.example .env
# Edit .env with your keys

# Run
python -m chainpulse
```

## Configuration

```env
# RPC Providers
ALCHEMY_API_KEY=your_alchemy_key
HELIUS_API_KEY=your_helius_key

# AI Engine
MIMO_API_KEY=your_mimo_key

# Wallets to Monitor
EVM_WALLETS=0xabc...,0xdef...
SOLANA_WALLETS=Fd6z...,7a21...

# Delivery
TELEGRAM_BOT_TOKEN=your_bot_token
TELEGRAM_CHAT_ID=your_chat_id
DISCORD_WEBHOOK_URL=your_webhook
```

## Project Structure

```
chainpulse/
├── __init__.py
├── __main__.py          # Entry point
├── config.py            # Configuration management
├── agent.py             # Main agent loop
├── chains/
│   ├── __init__.py
│   ├── evm.py           # EVM chain client (Alchemy)
│   ├── solana.py        # Solana client (Helius)
│   └── base.py          # Base chain interface
├── detectors/
│   ├── __init__.py
│   ├── anomaly.py       # Anomaly detection engine
│   ├── scam.py          # Scam contract detection
│   └── patterns.py      # Pattern analysis
├── delivery/
│   ├── __init__.py
│   ├── telegram.py      # Telegram bot delivery
│   ├── discord.py       # Discord webhook delivery
│   ├── email.py         # Email digest delivery
│   └── voice.py         # MiMo TTS voice generation
├── utils/
│   ├── __init__.py
│   ├── pricing.py       # Price fetching (DeFiLlama)
│   └── formatting.py    # Output formatting
└── requirements.txt
```

## Why MiMo?

ChainPulse leverages three unique capabilities of Xiaomi MiMo:

| Capability | Use Case |
|------------|----------|
| **Reasoning** (MiMo-V2.5-Pro) | Anomaly pattern matching, risk scoring, contract analysis |
| **Multimodal** | Transaction screenshot analysis, flow visualization |
| **TTS** | Voice-first daily briefings for hands-free monitoring |

No other model family covers all three at this quality level.

## Roadmap

- [ ] DeFi position tracking (LP, lending, staking)
- [ ] NFT portfolio valuation
- [ ] Cross-chain bridge monitoring
- [ ] Tax report generation
- [ ] Mobile app with push notifications

## License

MIT License — see [LICENSE](LICENSE) for details.

---

<p align="center">
  Built by an independent developer · Powered by <a href="https://mimo.xiaomi.com/">Xiaomi MiMo</a>
</p>
