<!-- devloop-doc story=OLD-4 task=OLD-6 -->
# OLD-6 · average_duration raises ValueError for no notation or a rejected one, and takes a tuple or a generator

Story: [OLD-4](README.md)

| Item | Value |
|---|---|
| Type | Task |
| Result | done, the reviews passed on `2bdf850` |
| Fix rounds | 0 |
| Commits | [`ee4ac8c...2bdf850`](https://github.com/eunhyechoicode/devloop-paca-trial/compare/ee4ac8c1a6fa8307c3dffb0a27e47cdebc80a19d...2bdf85096cb22b00672dae77b10bf2c1583474a0) |
| Lane | normal |
| Developer | Claude Opus 5.6 medium |
| Review | Claude Opus 5.6 medium |
| Filter | Claude Sonnet 5.6 low |

## What changed

<!-- what-changed:start -->
`average_duration` in `durations.py` raises `ValueError("there is no duration to average")` when there is no
notation; before, it ended in a `ZeroDivisionError`. The check looks at the list the function built, not at
`texts`, so that a generator that yields nothing gives the same error as an empty list.
A rejected notation, a tuple and a generator already worked; `tests/test_durations.py` now has tests for them
and for both empty cases.
<!-- what-changed:end -->

## Review history

| Round | Commit | Review | Filter |
|---|---|---|---|
| 1 | [`2bdf850`](https://github.com/eunhyechoicode/devloop-paca-trial/commit/2bdf85096cb22b00672dae77b10bf2c1583474a0) | PASS | PASS |

## Review reports

### Round 1 · Review: OLD-6 — PASS

`average_duration` raises a clear `ValueError` when there is no duration, and every acceptance point has a test.

Commits: ee4ac8c..2bdf850  ·  Checks: `python3 -m unittest discover -s tests` OK (35 tests); there is no build (README.md)

Also checked:
- An empty list, tuple and generator all raise `ValueError: there is no duration to average`; a rejected notation raises the `ValueError` of `parse_duration`, also from a generator.
- In a copy, each of these makes a new test fail: no check for an empty input, the check on `texts` instead of `seconds`, `len(texts)` instead of `len(seconds)`, and skipping the rejected notation.
- Scope: two lines in `average_duration` and its tests; the rounding and the other functions are untouched.

#### Findings
None.

### Round 1 · Filter: OLD-6 — PASS

No finding in the review and no failed check: kept 0, dropped 0.

Commits: ee4ac8c..2bdf850  ·  Review: PASS

#### Findings
None.

#### Dropped
