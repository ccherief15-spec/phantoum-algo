"""Data status helpers. Missing data is never replaced with guessed values."""
from .providers import MarketDataProvider


def market_status(provider: MarketDataProvider, symbol: str) -> str:
    observation = provider.latest(symbol)
    if observation is None:
        return f"{symbol}: DATA UNAVAILABLE"
    return (
        f"{symbol}: observation received from {observation.source}; "
        f"validate timestamp and data quality before display."
    )
