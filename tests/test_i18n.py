import unittest

from phantom.i18n import (
    SUPPORTED_LANGUAGES, load_language, normalize_language,
    text_direction, translate,
)


class LocalizationTests(unittest.TestCase):
    def test_all_bundled_languages_load(self):
        for language in SUPPORTED_LANGUAGES:
            with self.subTest(language=language):
                self.assertIn("app_title", load_language(language))

    def test_region_locale_is_normalized(self):
        self.assertEqual(normalize_language("fr-FR"), "fr")

    def test_unknown_language_falls_back_to_english(self):
        self.assertEqual(normalize_language("xx-XX"), "en")
        self.assertEqual(translate("mode", "xx"), translate("mode", "en"))

    def test_arabic_is_right_to_left(self):
        self.assertEqual(text_direction("ar"), "rtl")

    def test_english_is_left_to_right(self):
        self.assertEqual(text_direction("en"), "ltr")


if __name__ == "__main__":
    unittest.main()
