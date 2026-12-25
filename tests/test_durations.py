import unittest

from durations import format_seconds


class FormatSeconds(unittest.TestCase):
    def test_minutes_and_seconds(self):
        self.assertEqual(format_seconds(0), "0:00")
        self.assertEqual(format_seconds(65), "1:05")

    def test_hours(self):
        self.assertEqual(format_seconds(3665), "1:01:05")

    def test_negative(self):
        with self.assertRaises(ValueError):
            format_seconds(-1)


if __name__ == "__main__":
    unittest.main()
