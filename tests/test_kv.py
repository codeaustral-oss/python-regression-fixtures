from unittest import TestCase

from src.regression_fixtures import parse_key_values


class KeyValueParsingTests(TestCase):
    def test_trims_keys_and_values(self):
        self.assertEqual(
            parse_key_values(" owner = codeaustral , repo = oss "),
            {"owner": "codeaustral", "repo": "oss"},
        )

    def test_rejects_items_without_separator(self):
        with self.assertRaises(ValueError):
            parse_key_values("owner=codeaustral,broken")
