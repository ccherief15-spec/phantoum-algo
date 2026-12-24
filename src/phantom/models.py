"""Typed contracts for read-only market observations.

These models describe data; they do not generate trading instructions.
"""
from dataclasses import dataclass
from datetime import datetime, timezone
from decimal import Decimal
from typing import Optional


@dataclass(frozen=True)
class MarketObservation:
    symbol: str
    price: Decimal
    currency: str
    source: str
    observed_at: datetime
    market_type: str  # "spot" or "future"
    status: str = "ok"
    note: Optional[str] = None


@dataclass(frozen=True)
class ValidationResult:
    valid: bool
    reasons: tuple[str, ...]


def validate_observation(item: MarketObservation, *, max_age_seconds: int = 300,
                         now: Optional[datetime] = None) -> ValidationResult:
    """Reject missing, malformed, stale, or future-dated observations."""
    reasons: list[str] = []
    if item.symbol not in {"XAUUSD", "GC"}:
        reasons.append("unsupported_symbol")
    if item.market_type not in {"spot", "future"}:
        reasons.append("invalid_market_type")
    if item.symbol == "XAUUSD" and item.market_type != "spot":
        reasons.append("XAUUSD_must_be_spot")
    if item.symbol == "GC" and item.market_type != "future":
        reasons.append("GC_must_be_future")
    if item.price <= 0:
        reasons.append("price_must_be_positive")
    if not item.source.strip():
        reasons.append("missing_source")
    if not item.currency.strip():
        reasons.append("missing_currency")
    if item.status != "ok":
        reasons.append("source_status_not_ok")
    current = now or datetime.now(timezone.utc)
    stamp = item.observed_at
    if stamp.tzinfo is None:
        reasons.append("timestamp_must_include_timezone")
    else:
        age = (current - stamp).total_seconds()
        if age < -30:
            reasons.append("timestamp_in_future")
        elif age > max_age_seconds:
            reasons.append("stale_observation")
    return ValidationResult(not reasons, tuple(reasons))
