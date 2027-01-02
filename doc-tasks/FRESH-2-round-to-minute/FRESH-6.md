<!-- devloop-doc story=FRESH-2 task=FRESH-6 -->
# FRESH-6 · round_to_minute raises ValueError for every notation that parse_duration rejects, with its tests

Story: [FRESH-2](README.md)

| Item | Value |
|---|---|
| Type | Task |
| Result | done, the reviews passed on `a8c0298` |
| Fix rounds | 0 |
| Commits | [`95b5918...a8c0298`](https://github.com/eunhyechoicode/devloop-paca-trial/compare/95b59188b264de141941d440ebe79d2855ad8adf...a8c0298f6291136f11992980f8cfac377a629319) |
| Lane | normal |
| Developer | Claude Opus 5.6 medium |
| Review | Claude Opus 5.6 medium |
| Filter | Claude Sonnet 5.6 low |

## What changed

<!-- what-changed:start -->
A new test, `RoundToMinute.test_rejected_notation`, shows that `round_to_minute` raises `ValueError` for six
texts that are no duration notation: "", "65", "abc", "1:60", "1:5" and " 1:05".
The function raised for all of them already, because it reads the text with `parse_duration`; it has no check
of its own, so the rule for what a notation is stays in one place.
File: `tests/test_durations.py`; `durations.py` did not change.
<!-- what-changed:end -->

## Review history

| Round | Commit | Review | Filter |
|---|---|---|---|
| 1 | [`a8c0298`](https://github.com/eunhyechoicode/devloop-paca-trial/commit/a8c0298f6291136f11992980f8cfac377a629319) | PASS | PASS |

## Review reports

### Round 1 · Review: FRESH-6 — PASS

round_to_minute raises ValueError for all six notations, and each one is tested; no findings.

Commits: 95b5918..a8c0298  ·  Checks: python3 -m unittest discover -s tests OK (44 tests)

Also run: in a copy where round_to_minute no longer goes through parse_duration and accepts anything, the new test fails for each of the six notations separately.
Scope: one test in the style of the tests around it; durations.py is unchanged.

#### Findings
None.

### Round 1 · Filter: FRESH-6 — PASS

kept 0, dropped 0: the review has no blocker, no nit and no failed check

Commits: 95b5918..a8c0298  ·  Review: PASS

#### Findings
None.

#### Dropped
None.
