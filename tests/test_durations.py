import unittest

from durations import (
    average_duration,
    format_seconds,
    is_duration,
    parse_duration,
    round_to_minute,
    subtract_durations,
    sum_durations,
)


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

    def test_later_field_60_or_more(self):
        for text in ("1:60", "1:75:00"):
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    parse_duration(text)

    def test_later_field_not_two_digits(self):
        for text in ("1:5", "1:005", "1:5:00"):
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    parse_duration(text)

    def test_not_the_notation(self):
        for text in ("", "65", "1:02:03:04", "a:05", "-1:05", "1:05.5"):
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    parse_duration(text)

    def test_only_digits_0_to_9(self):
        for text in (" 1:05", "+1:05", ":05", "1:05\n", "1_0:05", "\u0661:05", "1:0\u0665"):
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    parse_duration(text)


class IsDuration(unittest.TestCase):
    def test_accepted_notation(self):
        for text in ("1:05", "1:01:05"):
            with self.subTest(text=text):
                self.assertIs(is_duration(text), True)

    def test_rejected_notation(self):
        for text in ("abc", "", "1:75"):
            with self.subTest(text=text):
                self.assertIs(is_duration(text), False)


class SumDurations(unittest.TestCase):
    def test_minutes_and_seconds(self):
        self.assertEqual(sum_durations(["1:05", "0:55"]), "2:00")

    def test_crosses_the_hour(self):
        self.assertEqual(sum_durations(["59:30", "0:30"]), "1:00:00")

    def test_mixed_notations(self):
        self.assertEqual(sum_durations(["1:01:05", "2:55"]), "1:04:00")

    def test_one_notation(self):
        self.assertEqual(sum_durations(["1:01:05"]), "1:01:05")

    def test_empty_list(self):
        self.assertEqual(sum_durations([]), "0:00")

    def test_rejected_notation(self):
        with self.assertRaises(ValueError):
            sum_durations(["1:05", "abc"])

    def test_tuple(self):
        self.assertEqual(sum_durations(("1:05", "0:55")), "2:00")

    def test_generator(self):
        self.assertEqual(sum_durations(text for text in ("1:05", "0:55")), "2:00")


class AverageDurations(unittest.TestCase):
    def test_minutes_and_seconds(self):
        self.assertEqual(average_duration(["1:00", "2:00", "3:00"]), "2:00")

    def test_mixed_notations(self):
        self.assertEqual(average_duration(["59:30", "1:00:30"]), "1:00:00")

    def test_rounds_to_nearest_second(self):
        self.assertEqual(average_duration(["0:01", "0:01", "0:02"]), "0:01")
        self.assertEqual(average_duration(["0:01", "0:02", "0:02"]), "0:02")

    def test_half_a_second_goes_up(self):
        self.assertEqual(average_duration(["0:01", "0:02"]), "0:02")
        self.assertEqual(average_duration(["0:02", "0:03"]), "0:03")

    def test_one_notation(self):
        self.assertEqual(average_duration(["1:01:05"]), "1:01:05")

    def test_empty_list(self):
        with self.assertRaisesRegex(ValueError, "no duration"):
            average_duration([])

    def test_rejected_notation(self):
        with self.assertRaises(ValueError):
            average_duration(["1:05", "abc"])

    def test_tuple(self):
        self.assertEqual(average_duration(("1:05", "0:55")), "1:00")

    def test_generator(self):
        self.assertEqual(average_duration(text for text in ("1:05", "0:55")), "1:00")

    def test_empty_generator(self):
        with self.assertRaisesRegex(ValueError, "no duration"):
            average_duration(text for text in ())


class SubtractDurations(unittest.TestCase):
    def test_minutes_and_seconds(self):
        self.assertEqual(subtract_durations("2:00", "0:55"), "1:05")

    def test_mixed_notations(self):
        self.assertEqual(subtract_durations("1:04:00", "2:55"), "1:01:05")
        self.assertEqual(subtract_durations("1:00:00", "0:30"), "59:30")

    def test_same_length(self):
        self.assertEqual(subtract_durations("1:05", "1:05"), "0:00")
        self.assertEqual(subtract_durations("60:00", "1:00:00"), "0:00")

    def test_first_smaller(self):
        with self.assertRaisesRegex(ValueError, "first duration"):
            subtract_durations("0:55", "2:00")

    def test_rejected_notation(self):
        for first, second in (("abc", "0:55"), ("2:00", "abc")):
            with self.subTest(first=first, second=second):
                with self.assertRaisesRegex(ValueError, "M:SS"):
                    subtract_durations(first, second)


class RoundToMinute(unittest.TestCase):
    def test_less_than_half_a_minute_goes_down(self):
        self.assertEqual(round_to_minute("1:29"), "1:00")

    def test_half_a_minute_goes_up(self):
        self.assertEqual(round_to_minute("1:30"), "2:00")

    def test_whole_minute(self):
        self.assertEqual(round_to_minute("1:00"), "1:00")

    def test_less_than_a_minute(self):
        self.assertEqual(round_to_minute("0:29"), "0:00")
        self.assertEqual(round_to_minute("0:30"), "1:00")

    def test_hours(self):
        self.assertEqual(round_to_minute("1:01:29"), "1:01:00")
        self.assertEqual(round_to_minute("1:01:30"), "1:02:00")

    def test_crosses_the_hour(self):
        self.assertEqual(round_to_minute("59:30"), "1:00:00")

    def test_rejected_notation(self):
        for text in ("", "65", "abc", "1:60", "1:5", " 1:05"):
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    round_to_minute(text)


if __name__ == "__main__":
    unittest.main()
