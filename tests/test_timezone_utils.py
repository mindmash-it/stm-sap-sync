import unittest
from datetime import datetime, timezone

from src.utils.timezone_utils import APP_TIMEZONE, local_now


class LocalNowTestCase(unittest.TestCase):
    def test_converts_utc_to_app_timezone(self):
        utc = datetime(2026, 8, 20, 5, 0, tzinfo=timezone.utc)
        local = local_now(utc)
        self.assertEqual(local.tzinfo, APP_TIMEZONE)
        self.assertEqual(local.hour, 7)  # CEST = UTC+2 in August

    def test_winter_time_offset(self):
        utc = datetime(2026, 1, 20, 6, 0, tzinfo=timezone.utc)
        local = local_now(utc)
        self.assertEqual(local.hour, 7)  # CET = UTC+1 in January


if __name__ == '__main__':
    unittest.main()
