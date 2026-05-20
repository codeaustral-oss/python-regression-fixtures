import json
from pathlib import Path
from unittest import TestCase

from src.regression_fixtures import inclusive_days


class DateFixtureTests(TestCase):
    def test_fixture_date_ranges_are_inclusive(self):
        fixtures = json.loads(Path("fixtures/date_ranges.json").read_text())
        for fixture in fixtures:
            self.assertEqual(
                inclusive_days(fixture["start"], fixture["end"]),
                fixture["expected_days"],
            )

    def test_rejects_reversed_ranges(self):
        with self.assertRaises(ValueError):
            inclusive_days("2026-01-03", "2026-01-01")
