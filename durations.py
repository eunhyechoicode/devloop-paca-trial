"""Write a number of seconds the way people read it."""


def format_seconds(seconds):
    """65 becomes "1:05" and 3665 becomes "1:01:05"."""
    if seconds < 0:
        raise ValueError("seconds must not be negative")
    minutes, seconds = divmod(int(seconds), 60)
    hours, minutes = divmod(minutes, 60)
    if hours:
        return f"{hours}:{minutes:02}:{seconds:02}"
    return f"{minutes}:{seconds:02}"
