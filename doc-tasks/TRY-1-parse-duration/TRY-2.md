<!-- devloop-doc story=TRY-1 task=TRY-2 -->
# TRY-2 · parse_duration turns valid M:SS and H:MM:SS back into seconds

Story: [TRY-1](README.md)

| Item | Value |
|---|---|
| Type | Task |
| Result | done, the reviews passed on `1da1325` |
| Fix rounds | 0 |
| Commits | [`4faa47d...1da1325`](https://github.com/eunhyechoicode/devloop-paca-trial/compare/4faa47d7c61e6d9f97735f47a8cb8b62724a487d...1da13257495093bf1429d5595a14970c865da1b3) |
| Lane | normal |
| Developer | Claude Opus 5.6 medium |
| Review | GPT-6.3-Astra medium |
| Filter | Claude Sonnet 5.6 low |

## What changed

<!-- what-changed:start -->
Added `parse_duration` to `durations.py`, below `format_seconds`, so that text in the `M:SS` or
`H:MM:SS` notation can be read back into an integer number of seconds. It splits the text on the
colon and adds the fields up from the left, multiplying by 60 at each step, so the leading field may
be any size (`"75:00"` is 4500). `tests/test_durations.py` has a new `ParseDuration` class for it.
This task did not check its input; TRY-3 does.
<!-- what-changed:end -->

## Review history

| Round | Commit | Review | Filter |
|---|---|---|---|
| 1 | [`1da1325`](https://github.com/eunhyechoicode/devloop-paca-trial/commit/1da13257495093bf1429d5595a14970c865da1b3) | PASS | PASS |

## Review reports

### Round 1 · Review: TRY-2 — PASS

Both formats and large leading fields parse correctly. The formatter and existing test cases are unchanged.

Commits: 4faa47d..1da1325 · Checks: python3 -m unittest discover -s tests passed all 8 tests. README specifies no build. No AGENTS.md is present.

All 100,001 values from 0 through 100,000 seconds round-tripped as integers. Independent in-memory mutations confirmed the tests detect float returns and wrapping at 24 hours.

#### Findings
None. Malformed input is reserved for TRY-3.

### Round 1 · Filter: TRY-2 — PASS

No blockers to weigh: kept 0, dropped 0

Commits: 4faa47d..1da1325  ·  Review: PASS

#### Findings
None.

#### Dropped
None.
