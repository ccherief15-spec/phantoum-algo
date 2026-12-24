"""Run the PHANTOM ALGO status screen."""
from .providers import UnavailableProvider
from .status import market_status


def main() -> None:
    print("PHANTOM ALGO — منصة تعليمية وتحليلية للذهب فقط")
    print("الوضع: قراءة فقط | تنفيذ الأوامر: معطّل | النشر: يتطلب موافقة")
    provider = UnavailableProvider()
    print(market_status(provider, "XAUUSD"))
    print(market_status(provider, "GC"))
    print("لا توجد أسعار مباشرة موصولة في هذه النسخة.")


if __name__ == "__main__":
    main()
