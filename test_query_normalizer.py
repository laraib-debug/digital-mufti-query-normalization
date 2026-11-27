
import unittest

from query_normalizer import normalize_query, MAX_QUERY_LENGTH


class TestQueryNormalizer(unittest.TestCase):

    def test_extra_spaces(self):
        self.assertEqual(
            normalize_query("  Hello   World  "),
            "hello world"
        )

    def test_uppercase_english(self):
        self.assertEqual(
            normalize_query("WHAT IS FASTING?"),
            "what is fasting?"
        )

    def test_urdu_text(self):
        self.assertEqual(
            normalize_query("روزہ کیا ہے؟"),
            "روزہ کیا ہے؟"
        )

    def test_roman_urdu(self):
        self.assertEqual(
            normalize_query("Roza Kya Hai?"),
            "roza kya hai?"
        )

    def test_empty_input(self):
        self.assertEqual(normalize_query(""), "")

    def test_spaces_only(self):
        self.assertEqual(normalize_query("    "), "")

    def test_repeated_punctuation(self):
        self.assertEqual(
            normalize_query("What is Islam???"),
            "what is islam?"
        )

    def test_urdu_repeated_punctuation(self):
        self.assertEqual(
            normalize_query("آپ کیسے ہیں؟؟؟"),
            "آپ کیسے ہیں؟"
        )

    def test_non_string_input(self):
        with self.assertRaises(TypeError):
            normalize_query(123)

    def test_zero_width_space_roman_urdu(self):
        self.assertEqual(
            normalize_query("Roza\u200bkya hai"),
            "roza kya hai"
        )

    def test_zero_width_space_urdu(self):
        self.assertEqual(
            normalize_query("روزہ\u200bکیا ہے"),
            "روزہ کیا ہے"
        )

    def test_unicode_nfc_normalization(self):
        self.assertEqual(
            normalize_query("cafe\u0301"),
            "café"
        )

    def test_byte_order_mark(self):
        self.assertEqual(
            normalize_query("\ufeffHello"),
            "hello"
        )

    def test_query_length_limit(self):
        with self.assertRaises(ValueError):
            normalize_query("a" * (MAX_QUERY_LENGTH + 1))

    def test_maximum_allowed_length(self):
        query = "a" * MAX_QUERY_LENGTH
        self.assertEqual(len(normalize_query(query)), MAX_QUERY_LENGTH)

    def test_preserve_zero_width_joiner(self):
        query = "ب\u200dت"
        self.assertEqual(normalize_query(query), query)

    def test_preserve_zero_width_non_joiner(self):
        query = "ب\u200cت"
        self.assertEqual(normalize_query(query), query)


if __name__ == "__main__":
    unittest.main()
