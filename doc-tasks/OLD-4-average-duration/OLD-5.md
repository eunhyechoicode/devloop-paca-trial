<!-- devloop-doc story=OLD-4 task=OLD-5 -->
# OLD-5 · average_duration returns the mean of duration notations, rounded to whole seconds with a half going up

Story: [OLD-4](README.md)

| Item | Value |
|---|---|
| Type | Task |
| Result | done, the reviews passed on `ee4ac8c` |
| Fix rounds | 0 |
| Commits | [`b2b1ea4...ee4ac8c`](https://github.com/eunhyechoicode/devloop-paca-trial/compare/b2b1ea4f5a649c694267ce6b0528890df8f453f7...ee4ac8c1a6fa8307c3dffb0a27e47cdebc80a19d) |
| Lane | normal |
| Developer | Claude Opus 5.6 medium |
| Review | Claude Opus 5.6 medium |
| Filter | Claude Sonnet 5.6 low |

## What changed

<!-- what-changed:start -->
`durations.py` has a new function `average_duration(texts)` after `sum_durations`. It reads the notations into
a list with `parse_duration` and writes their mean with `format_seconds`. The rounding is done in whole numbers
from the total and the count, so that every half second goes up: Python's `round` sends a half to the even
number, and would turn the mean of "0:02" and "0:03" into "0:02".
`tests/test_durations.py` has a new class `AverageDurations`, with an odd and an even case for the half second.
<!-- what-changed:end -->

## Review history

| Round | Commit | Review | Filter |
|---|---|---|---|
| 1 | [`ee4ac8c`](https://github.com/eunhyechoicode/devloop-paca-trial/commit/ee4ac8c1a6fa8307c3dffb0a27e47cdebc80a19d) | PASS | PASS |

## Review reports

### Round 1 · Review: OLD-5 — PASS

`average_duration` does what the task asks, in integer arithmetic, and every acceptance point has a test.

Commits: b2b1ea4..ee4ac8c  ·  Checks: `python3 -m unittest discover -s tests` OK (30 tests); there is no build (README.md)

Also checked:
- 50,000 random lists of 1 to 9 notations give the same result as an exact calculation with fractions, half a second up.
- In a copy, rounding down, Python's `round` and rounding up each make at least one of the new tests fail.
- Scope: only `durations.py` and its tests changed; the other functions are untouched, and no similar function existed.
- No notation at all raises ZeroDivisionError today; that case is OLD-6 and is not a finding here.

#### Findings
- [nit] tests/test_durations.py:99 — the class is called `AverageDurations`, but the function is `average_duration` — rename it to `AverageDuration`.

### Round 1 · Filter: OLD-5 — PASS

No blocker in the review and no failed check: kept 0, dropped 0.

Commits: b2b1ea4..ee4ac8c  ·  Review: PASS

#### Findings
- [nit] tests/test_durations.py:99 — the class is `AverageDurations`, the function `average_duration` — rename to `AverageDuration`.

#### Dropped
