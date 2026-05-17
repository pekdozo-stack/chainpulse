"""Output formatting utilities."""

from datetime import datetime, timezone, timedelta

WIB = timezone(timedelta(hours=7))


def format_portfolio(portfolio: dict, anomalies: list = None) -> str:
    """Format portfolio data as a readable message."""
    now = datetime.now(WIB)
    total = portfolio.get("total_usd", 0)

    lines = [
        f"📊 <b>ChainPulse Portfolio Briefing</b>",
        f"🕐 {now.strftime('%B %d, %Y at %H:%M WIB')}",
        "",
        f"💰 <b>Total Value:</b> ${total:,.2f}",
        "",
        "<b>Chain Breakdown:</b>",
    ]

    for chain_name, data in portfolio.get("chains", {}).items():
        usd = data.get("usd_value", 0)
        symbol = data.get("symbol", "?")
        pct = (usd / total * 100) if total > 0 else 0
        lines.append(f"  • {chain_name.title()}: ${usd:,.2f} ({pct:.1f}%)")

    if anomalies:
        lines.extend(["", "⚠️ <b>Alerts:</b>"])
        for a in anomalies:
            emoji = {"critical": "🔴", "high": "🟠", "medium": "🟡"}.get(a.severity, "ℹ️")
            lines.append(f"  {emoji} {a.summary}")

    return "\n".join(lines)


def format_alert(anomaly) -> str:
    """Format a single anomaly alert."""
    emoji = {"critical": "🚨", "high": "⚠️", "medium": "⚡"}.get(anomaly.severity, "ℹ️")
    return (
        f"{emoji} <b>Anomaly Detected</b>\n"
        f"Chain: {anomaly.chain}\n"
        f"Wallet: {anomaly.wallet[:10]}...\n\n"
        f"{anomaly.summary}\n\n"
        f"{anomaly.details}\n\n"
        f"💡 {anomaly.recommendation}"
    )
