import unittest
from datetime import datetime, timedelta, timezone
from decimal import Decimal

from phantom.models import MarketObservation, validate_observation


class ObservationValidationTests(unittest.TestCase):
    def make_item(self, **changes):
        values = dict(
            symbol="XAUUSD", price=Decimal("2000.25"), currency="USD",
            source="Example test fixture", observed_at=datetime.now(timezone.utc),
            market_type="spot", status="ok",
        )
        values.update(changes)
        return MarketObservation(**values)

    def test_accepts_valid_spot_observation(self):
        self.assertTrue(validate_observation(self.make_item()).valid)

    def test_rejects_stale_observation(self):
        old = datetime.now(timezone.utc) - timedelta(minutes=10)
        result = validate_observation(self.make_item(observed_at=old))
        self.assertIn("stale_observation", result.reasons)

    def test_rejects_wrong_market_type(self):
        result = validate_observation(self.make_item(market_type="future"))
        self.assertIn("XAUUSD_must_be_spot", result.reasons)

    def test_rejects_unsupported_symbol(self):
        result = validate_observation(self.make_item(symbol="EURUSD"))
        self.assertIn("unsupported_symbol", result.reasons)

    def test_rejects_naive_timestamp(self):
        result = validate_observation(self.make_item(observed_at=datetime.now()))
        self.assertIn("timestamp_must_include_timezone", result.reasons)


if __name__ == "__main__":
    unittest.main()
