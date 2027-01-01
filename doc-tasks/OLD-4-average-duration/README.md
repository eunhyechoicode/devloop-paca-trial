<!-- devloop-doc story=OLD-4 pr=5 tasks=2 -->
# OLD-4 · average_duration gives the mean of several duration notations as a notation

| Item | Value |
|---|---|
| Pull request | [#5](https://github.com/eunhyechoicode/devloop-paca-trial/pull/5) |
| Branch | `story/OLD-4-average-duration` |
| Base commit | [`b2b1ea4`](https://github.com/eunhyechoicode/devloop-paca-trial/commit/b2b1ea4f5a649c694267ce6b0528890df8f453f7) |
| Started | 2027-01-01 02:54:35 UTC |
| Work items | 2 |
| Team | devloop-conductor: Claude Fable 5.2 · devloop-developer: Claude Opus 5.6 medium · devloop-developer-hard: Claude Opus 5.6 xhigh · devloop-reviewer: Claude Opus 5.6 medium · devloop-reviewer-hard: Claude Opus 5.6 high · devloop-filter: Claude Sonnet 5.6 low · devloop-filter-hard: Claude Opus 5.6 medium |

## Why

Whoever uses `durations.py` can add duration notations and take one from another, but cannot get their mean. A new function `average_duration(texts)` gives the mean of several duration notations as a notation, so that "1:00", "2:00" and "3:00" give "2:00". The request, in the user's words: "Add average_duration(texts) to durations.py: the mean of several duration notations, as a notation. For example 1:00, 2:00 and 3:00 give 2:00. Seconds are rounded to the nearest whole one, and a half goes up. With no notation at all it raises a ValueError that says so."

## Acceptance criteria

- `average_duration(["1:00", "2:00", "3:00"])` in `durations.py` returns the string "2:00".
- The notations may have different forms and the result is written as `format_seconds` writes it: `average_duration(["59:30", "1:00:30"])` returns "1:00:00".
- A mean that is no whole number of seconds is rounded to the nearest whole second: `average_duration(["0:01", "0:01", "0:02"])` returns "0:01", and `average_duration(["0:01", "0:02", "0:02"])` returns "0:02".
- A mean that ends in exactly half a second goes up: `average_duration(["0:01", "0:02"])` returns "0:02", and `average_duration(["0:02", "0:03"])` returns "0:03".
- One notation alone gives that same length: `average_duration(["1:01:05"])` returns "1:01:05".
- With no notation at all, as in `average_duration([])`, it raises `ValueError` with a message that says that there is no duration.
- When one of the notations is not one that `parse_duration` accepts, it raises `ValueError`.
- A tuple or a generator of notations gives the same result as a list, as with `sum_durations`, and a generator that yields nothing raises the same `ValueError` as an empty list.
- `tests/test_durations.py` has a test for each point above, and `python3 -m unittest discover -s tests` passes.

## Work items

| Key | Type | Summary | Done by | Last commit | Fix rounds | Review | Filter |
|---|---|---|---|---|---|---|---|
| [OLD-5](OLD-5.md) | Task | average_duration returns the mean of duration notations, rounded to whole seconds with a half going up | AI, normal lane | [`ee4ac8c`](https://github.com/eunhyechoicode/devloop-paca-trial/commit/ee4ac8c1a6fa8307c3dffb0a27e47cdebc80a19d) | 0 | PASS | PASS |
| [OLD-6](OLD-6.md) | Task | average_duration raises ValueError for no notation or a rejected one, and takes a tuple or a generator | AI, normal lane | [`2bdf850`](https://github.com/eunhyechoicode/devloop-paca-trial/commit/2bdf85096cb22b00672dae77b10bf2c1583474a0) | 0 | PASS | PASS |

## Found in review

| Where | Review | Severity | Finding | Outcome |
|---|---|---|---|---|
| [OLD-5](OLD-5.md) | Review on `ee4ac8c` | nit | tests/test_durations.py:99 — the class is called `AverageDurations`, but the function is `average_duration` | noted; did not block |

## Pull request

The build and test, the acceptance review and the merge happen on the pull request after this page is written; their results are on the pull request and on the board.
