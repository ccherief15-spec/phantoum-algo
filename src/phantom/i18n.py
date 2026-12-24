"""Extensible localization with locale fallback and RTL metadata."""
import json
import locale as system_locale
from pathlib import Path
from typing import Any

_LOCALE_DIR = Path(__file__).with_name("locales")
SUPPORTED_LANGUAGES = ("ar", "en", "fr", "es", "de", "pt", "tr", "ru", "zh", "ja")
RTL_LANGUAGES = {"ar", "fa", "he", "ur", "ps", "sd", "ug", "yi"}


def normalize_language(language: str | None) -> str:
    if not language:
        try:
            language = system_locale.getlocale()[0] or "en"
        except (ValueError, TypeError):
            language = "en"
    code = language.replace("_", "-").split("-", 1)[0].lower()
    return code if code in SUPPORTED_LANGUAGES else "en"


def load_language(language: str | None = None) -> dict[str, Any]:
    code = normalize_language(language)
    path = _LOCALE_DIR / f"{code}.json"
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def translate(key: str, language: str | None = None) -> str:
    messages = load_language(language)
    if key in messages:
        return str(messages[key])
    fallback = load_language("en")
    return str(fallback.get(key, key))


def text_direction(language: str | None = None) -> str:
    code = normalize_language(language)
    return "rtl" if code in RTL_LANGUAGES else "ltr"
