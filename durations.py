"""Write a number of seconds the way people read it."""

import re


def format_seconds(seconds):
    """65 becomes "1:05" and 3665 becomes "1:01:05"."""
    if seconds < 0:
        raise ValueError("seconds must not be negative")
    minutes, seconds = divmod(int(seconds), 60)
    hours, minutes = divmod(minutes, 60)
    if hours:
        return f"{hours}:{minutes:02}:{seconds:02}"
    return f"{minutes}:{seconds:02}"


def parse_duration(text):
    """Turn "1:05" into 65 and "1:01:05" into 3665."""
    if not re.fullmatch("[0-9]+(:[0-5][0-9]){1,2}", text):
        raise ValueError("duration must be M:SS or H:MM:SS")
    total = 0
    for field in text.split(":"):
        total = total * 60 + int(field)
    return total


def is_duration(text):
    """Turn "1:05" into True and "abc" into False."""
    try:
        parse_duration(text)
    except ValueError:
        return False
    return True


def sum_durations(texts):
    """Turn ["1:05", "0:55"] into "2:00"."""
    return format_seconds(sum(parse_duration(text) for text in texts))


def average_duration(texts):
    """Turn ["1:00", "2:00"] into "1:30"; half a second goes up."""
    seconds = [parse_duration(text) for text in texts]
    if not seconds:
        raise ValueError("there is no duration to average")
    return format_seconds((2 * sum(seconds) + len(seconds)) // (2 * len(seconds)))


def subtract_durations(first, second):
    """Turn "2:00" and "0:55" into "1:05"."""
    first_seconds = parse_duration(first)
    second_seconds = parse_duration(second)
    if first_seconds < second_seconds:
        raise ValueError("first duration must not be smaller than the second")
    return format_seconds(first_seconds - second_seconds)


def round_to_minute(text):
    """Turn "1:29" into "1:00"; half a minute goes up."""
    return format_seconds((parse_duration(text) + 30) // 60 * 60)
