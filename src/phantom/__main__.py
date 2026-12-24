"""Run the PHANTOM ALGO status screen in the selected language."""
import argparse

from .i18n import SUPPORTED_LANGUAGES, translate
from .providers import UnavailableProvider
from .status import market_status


def main() -> None:
    parser = argparse.ArgumentParser(description="PHANTOM ALGO")
    parser.add_argument("--lang", default=None, help="Language code: " + ", ".join(SUPPORTED_LANGUAGES))
    args = parser.parse_args()
    lang = args.lang
    print(translate("app_title", lang))
    print(translate("mode", lang))
    print(translate("execution", lang))
    print(translate("publishing", lang))
    provider = UnavailableProvider()
    for symbol in ("XAUUSD", "GC"):
        observation = provider.latest(symbol)
        print(f"{symbol}: {translate('unavailable', lang)}" if observation is None
              else market_status(provider, symbol))
    print(translate("no_feed", lang))


if __name__ == "__main__":
    main()
