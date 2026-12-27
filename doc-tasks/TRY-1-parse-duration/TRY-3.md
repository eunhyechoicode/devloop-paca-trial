<!-- devloop-doc story=TRY-1 task=TRY-3 -->
# TRY-3 · parse_duration rejects malformed durations with ValueError

Story: [TRY-1](README.md)

| Item | Value |
|---|---|
| Type | Task |
| Result | done, the reviews passed on `8044d17` |
| Fix rounds | 0 |
| Commits | [`1da1325...8044d17`](https://github.com/eunhyechoicode/devloop-paca-trial/compare/1da13257495093bf1429d5595a14970c865da1b3...8044d17515552bf1a3f8b28a49c93d7b86a68e40) |
| Lane | normal |
| Developer | Claude Opus 5.6 medium |
| Review | GPT-6.3-Astra medium |
| Filter | Claude Sonnet 5.6 low |

## What changed

<!-- what-changed:start -->
`parse_duration` in `durations.py` now matches the whole text against one regular expression before
it calculates, and raises `ValueError` when the text is not `M:SS` or `H:MM:SS`. The pattern names
the digits `0-9` itself because `int()` also accepts signs, spaces, underscores and non-ASCII digits.
Leading zeros in the leading field (`"01:05"`) stay valid on purpose. Four test methods in
`tests/test_durations.py` cover the rejected inputs.
<!-- what-changed:end -->

## Review history

| Round | Commit | Review | Filter |
|---|---|---|---|
| 1 | [`8044d17`](https://github.com/eunhyechoicode/devloop-paca-trial/commit/8044d17515552bf1a3f8b28a49c93d7b86a68e40) | PASS | PASS |

## Review reports

### Round 1 · Review: TRY-3 — PASS

The parser rejects malformed strings with ValueError and preserves TRY-2 behavior. The formatter and existing tests are unchanged.

Commits: 1da1325..8044d17 · Checks: python3 -m unittest discover -s tests passed all 12 tests. The README specifies no build. There is no AGENTS.md.

An independent field-by-field check agreed on 183,540 combinations, including leading zeros, whitespace, Unicode digits and range boundaries. Separate in-memory mutations allowing values above 59 or single-digit trailing fields both caused the corresponding tests to fail.

#### Findings
None.

### Round 1 · Filter: TRY-3 — PASS

No blockers to weigh: kept 0, dropped 0

Commits: 1da1325..8044d17  ·  Review: PASS

#### Findings
None.

#### Dropped
None.
