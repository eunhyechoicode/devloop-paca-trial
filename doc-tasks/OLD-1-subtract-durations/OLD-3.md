<!-- devloop-doc story=OLD-1 task=OLD-3 -->
# OLD-3 · subtract_durations in durations.py, with its tests

Story: [OLD-1](README.md)

| Item | Value |
|---|---|
| Type | Task |
| Result | done, the reviews passed on `919d76a` |
| Fix rounds | 0 |
| Commits | [`1b0b16b...919d76a`](https://github.com/eunhyechoicode/devloop-paca-trial/compare/1b0b16bbcd1cb8127784f4b5ba3f3b9b8089e97a...919d76a5720d64ce83d116aeddfff5744cdf5adb) |
| Lane | normal |
| Developer | Claude Opus 5.6 medium |
| Review | Claude Opus 5.6 medium |
| Filter | Claude Sonnet 5.6 low |

## What changed

<!-- what-changed:start -->
`durations.py` has a new function `subtract_durations(first, second)` after `sum_durations`. It reads both
notations with `parse_duration` and writes the difference with `format_seconds`. A first value smaller than
the second raises `ValueError` with a message of its own; there are no negative results.
`tests/test_durations.py` has a new class `SubtractDurations`. Its two error tests also check the message,
because `format_seconds` raises `ValueError` for a negative number too.
<!-- what-changed:end -->

## Review history

| Round | Commit | Review | Filter |
|---|---|---|---|
| 1 | [`919d76a`](https://github.com/eunhyechoicode/devloop-paca-trial/commit/919d76a5720d64ce83d116aeddfff5744cdf5adb) | PASS | PASS |

## Review reports

### Round 1 · Review: OLD-3 — PASS

subtract_durations meets every acceptance point, each point has a test that notices when it breaks, and nothing extra was added.

Commits: 1b0b16b..919d76a  ·  Checks: python3 -m unittest discover -s tests: Ran 25 tests, OK. npm test and npm run build do not apply: the repository has no package.json, and its README says there is nothing to build.

#### Evidence
- Correctness: 121 pairs of lengths from 0:00 to 100:00:00 give the same result as plain subtraction, and ValueError whenever the first is smaller.
- Tests: eight broken versions of the function in a copy each fail the suite: absolute difference, guard `<=`, guard removed, adding, returning seconds, comparing the strings, and accepting a bad first or second notation.
- Scope: only durations.py and tests/test_durations.py change. format_seconds, parse_duration and sum_durations are untouched.
- Rest of the code: semble and reading the module show no other function that does this. It reuses parse_duration and format_seconds.
- Rules: the commit message starts with the task key, the function has a docstring, and AGENTS.md is still true.

#### Findings
None.

### Round 1 · Filter: OLD-3 — PASS

The review has no blocker, no nit and no failed check: kept 0, dropped 0.

Commits: 1b0b16b..919d76a  ·  Review: PASS

#### Findings
None.

#### Dropped
None.
