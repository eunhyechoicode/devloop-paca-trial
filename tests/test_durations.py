import unittest

from durations import format_seconds, parse_duration


class FormatSeconds(unittest.TestCase):
    def test_minutes_and_seconds(self):
        self.assertEqual(format_seconds(0), "0:00")
        self.assertEqual(format_seconds(65), "1:05")

    def test_hours(self):
        self.assertEqual(format_seconds(3665), "1:01:05")

    def test_negative(self):
        with self.assertRaises(ValueError):
            format_seconds(-1)


class ParseDuration(unittest.TestCase):
    def test_minutes_and_seconds(self):
        self.assertEqual(parse_duration("1:05"), 65)
        self.assertIsInstance(parse_duration("1:05"), int)

    def test_hours(self):
        self.assertEqual(parse_duration("1:01:05"), 3665)
        self.assertIsInstance(parse_duration("1:01:05"), int)

    def test_zero(self):
        self.assertEqual(parse_duration("0:00"), 0)
        self.assertIsInstance(parse_duration("0:00"), int)

    def test_reverses_format_seconds(self):
        for n in (0, 59, 60, 3599, 3600, 86399, 90000):
            with self.subTest(n=n):
                self.assertEqual(parse_duration(format_seconds(n)), n)

    def test_large_leading_field(self):
        self.assertEqual(parse_duration("75:00"), 4500)
        self.assertEqual(parse_duration("25:00:00"), 90000)


if __name__ == "__main__":
    unittest.main()
