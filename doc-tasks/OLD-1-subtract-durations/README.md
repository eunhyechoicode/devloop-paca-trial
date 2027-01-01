<!-- devloop-doc story=OLD-1 pr=4 tasks=2 -->
# OLD-1 · subtract_durations gives the difference between two duration notations as a notation

| Item | Value |
|---|---|
| Pull request | [#4](https://github.com/eunhyechoicode/devloop-paca-trial/pull/4) |
| Branch | `story/OLD-1-subtract-durations` |
| Base commit | [`6ae4bda`](https://github.com/eunhyechoicode/devloop-paca-trial/commit/6ae4bda02232c7c3d80c3d4268dd0a8f1f7e7c1a) |
| Started | 2026-12-31 15:07:02 UTC |
| Work items | 2 |
| Team | devloop-conductor: Claude Fable 5.2 · devloop-developer: Claude Opus 5.6 medium · devloop-developer-hard: Claude Opus 5.6 xhigh · devloop-reviewer: Claude Opus 5.6 medium · devloop-reviewer-hard: Claude Opus 5.6 high · devloop-filter: Claude Sonnet 5.6 low · devloop-filter-hard: Claude Opus 5.6 medium |

## Why

Whoever uses `durations.py` can add duration notations with `sum_durations` but cannot take one from another. A new function `subtract_durations(first, second)` gives the difference between two duration notations as a notation, so that "2:00" and "0:55" give "1:05". The request, in the user's words: "두 시간 표기의 차이를 구하는 함수를 추가한다. 예: 2:00과 0:55의 차이는 1:05. 앞의 값이 더 작으면 오류를 낸다."

## Acceptance criteria

- `subtract_durations("2:00", "0:55")` in `durations.py` returns the string "1:05".
- The two notations may have different forms and the result is written as `format_seconds` writes it: `subtract_durations("1:04:00", "2:55")` returns "1:01:05", and `subtract_durations("1:00:00", "0:30")` returns "59:30".
- When both notations stand for the same length, the result is "0:00".
- When the first notation is smaller than the second, as in `subtract_durations("0:55", "2:00")`, it raises `ValueError`.
- When one of the two is not a notation that `parse_duration` accepts, it raises `ValueError`.
- `tests/test_durations.py` has a test for each point above, and `python3 -m unittest discover -s tests` passes.

## Work items

| Key | Type | Summary | Done by | Last commit | Fix rounds | Review | Filter |
|---|---|---|---|---|---|---|---|
| [OLD-2](OLD-2.md) | Task | Refresh the tool section of AGENTS.md | AI, normal lane | [`1b0b16b`](https://github.com/eunhyechoicode/devloop-paca-trial/commit/1b0b16bbcd1cb8127784f4b5ba3f3b9b8089e97a) | 0 | PASS | PASS |
| [OLD-3](OLD-3.md) | Task | subtract_durations in durations.py, with its tests | AI, normal lane | [`919d76a`](https://github.com/eunhyechoicode/devloop-paca-trial/commit/919d76a5720d64ce83d116aeddfff5744cdf5adb) | 0 | PASS | PASS |

## Found in review

The reviews found nothing to report.

## Pull request

The build and test, the acceptance review and the merge happen on the pull request after this page is written; their results are on the pull request and on the board.
