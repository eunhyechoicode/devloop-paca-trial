<!-- devloop-doc story=FRESH-2 task=FRESH-5 -->
# FRESH-5 · round_to_minute(text) rounds a notation to the nearest minute, with its tests

Story: [FRESH-2](README.md)

| Item | Value |
|---|---|
| Type | Task |
| Result | done, the reviews passed on `95b5918` |
| Fix rounds | 0 |
| Commits | [`348dc7d...95b5918`](https://github.com/eunhyechoicode/devloop-paca-trial/compare/348dc7ddf86922884fbed4dba4ee8b1b5a897724...95b59188b264de141941d440ebe79d2855ad8adf) |
| Lane | normal |
| Developer | Claude Opus 5.6 medium |
| Review | Claude Opus 5.6 medium |
| Filter | Claude Sonnet 5.6 low |

## What changed

<!-- what-changed:start -->
`durations.py` has a new function `round_to_minute(text)`, so that a caller can show a duration in whole
minutes without converting it by hand. It turns the text into seconds with `parse_duration`, rounds with
whole-number arithmetic and writes the result with `format_seconds`; neither of them changed.
Exactly half a minute goes up. The built-in `round` is not used, because it would turn "0:30" into "0:00".
Files: `durations.py`, `tests/test_durations.py` (class `RoundToMinute`).
<!-- what-changed:end -->

## Review history

| Round | Commit | Review | Filter |
|---|---|---|---|
| 1 | [`95b5918`](https://github.com/eunhyechoicode/devloop-paca-trial/commit/95b59188b264de141941d440ebe79d2855ad8adf) | PASS | PASS |

## Review reports

### Round 1 · Review: FRESH-5 — PASS

round_to_minute meets every acceptance point, each with a test; no findings.

Commits: 348dc7d..95b5918  ·  Checks: python3 -m unittest discover -s tests OK (43 tests)

Also run: in a copy, offset 29, offset 31 and no offset each make tests fail. A sweep of every second from 0 to 19999 rounds to the nearest minute, with half going up.
Scope: one function and its tests; it reuses parse_duration and format_seconds, and no existing function does the same. Tests for rejected notations are left to FRESH-6, as the task says.

#### Findings
None.

### Round 1 · Filter: FRESH-5 — PASS

kept 0, dropped 0: the review has no blocker, no nit and no failed check

Commits: 348dc7d..95b5918  ·  Review: PASS

#### Findings
None.

#### Dropped
None.
