from datetime import datetime, timedelta, timezone
import unittest

from ciso8601 import FixedOffset


class SubminuteTimezoneNames(unittest.TestCase):
    def test_matches_builtin_names_and_strftime(self):
        for offset in (0, 1, -1, 90, -90, 3600, -3600, 86399, -86399):
            with self.subTest(offset=offset):
                actual = FixedOffset(offset)
                expected = timezone(timedelta(seconds=offset))
                self.assertEqual(actual.tzname(None), expected.tzname(None))
                self.assertEqual(
                    datetime(2026, 1, 1, tzinfo=actual).strftime("%Z"),
                    datetime(2026, 1, 1, tzinfo=expected).strftime("%Z"),
                )
