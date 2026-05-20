from unittest import TestCase

from src.regression_fixtures import retry_schedule


class RetryScheduleTests(TestCase):
    def test_generates_capped_exponential_schedule(self):
        self.assertEqual(retry_schedule(5, base_seconds=2, cap_seconds=10), [2, 4, 8, 10, 10])

    def test_rejects_negative_attempts(self):
        with self.assertRaises(ValueError):
            retry_schedule(-1)
