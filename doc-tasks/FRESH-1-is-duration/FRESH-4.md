<!-- devloop-doc story=FRESH-1 task=FRESH-4 -->
# FRESH-4 · is_duration(text) answers True or False, with its tests

Story: [FRESH-1](README.md)

| Item | Value |
|---|---|
| Type | Task |
| Result | done, the reviews passed on `2492a78` |
| Fix rounds | 0 |
| Commits | [`6c71fcc...2492a78`](https://github.com/eunhyechoicode/devloop-paca-trial/compare/6c71fcc445532f9c90aed6f7ec83a5d3c34f3663...2492a78843197a10d559036576688319c14cb16b) |
| Lane | normal |
| Developer | Claude Opus 5.6 medium |
| Review | Claude Opus 5.6 medium |
| Filter | Claude Sonnet 5.6 low |

## What changed

<!-- what-changed:start -->
`durations.py` has a new function `is_duration(text)`, so that a caller can check a text before using it,
without an exception. It calls `parse_duration` and turns its `ValueError` into `False`; anything else is `True`.
The rule for what a notation is therefore stays in one place, and `parse_duration` itself did not change.
Files: `durations.py`, `tests/test_durations.py` (class `IsDuration`).
Limit: it is meant for texts only; values such as `None` or numbers are not handled.
<!-- what-changed:end -->

## Review history

| Round | Commit | Review | Filter |
|---|---|---|---|
| 1 | [`2492a78`](https://github.com/eunhyechoicode/devloop-paca-trial/commit/2492a78843197a10d559036576688319c14cb16b) | PASS | PASS |

## Review reports

### Round 1 · Review: FRESH-4 — PASS

is_duration asks parse_duration itself, so the two cannot disagree; every acceptance point is met and tested.

Commits: 6c71fcc..2492a78  ·  Checks: `python3 -m unittest discover -s tests` OK (37 tests)

#### What was tried
- Three faults put in a copy (rejected text gives True, accepted text gives False, ValueError not caught): the new tests fail each time.
- Also compared with parse_duration on "65", "1:02:03:04", " 1:05", "1:05\n", a non-ASCII digit, "100:00" and a 5000-digit number: same answer each time, nothing raised.
- Existing functions are untouched. No similar check exists elsewhere in the repository. Nothing beyond the task was added.

#### Findings
- [nit] durations.py:28 — the docstring gives two examples but not the rule — for example: `"""Tell whether parse_duration accepts text: True for "1:05", False for "abc"."""`

### Round 1 · Filter: FRESH-4 — PASS

kept 0, dropped 0

Commits: 6c71fcc..2492a78  ·  Review: PASS

#### Findings
- [nit] durations.py:28 — the docstring gives two examples but not the rule — say that it tells whether parse_duration accepts the text

#### Dropped
None.
