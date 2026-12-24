"""Read-only market data provider interfaces.

No network provider is enabled by default. Add a provider only after its
terms, coverage, timestamp semantics, and free-tier limits are documented.
"""
from abc import ABC, abstractmethod
from typing import Optional

from .models import MarketObservation


class MarketDataProvider(ABC):
    @abstractmethod
    def latest(self, symbol: str) -> Optional[MarketObservation]:
        """Return one sourced observation, or None when unavailable."""
        raise NotImplementedError


class UnavailableProvider(MarketDataProvider):
    def latest(self, symbol: str) -> Optional[MarketObservation]:
        return None
