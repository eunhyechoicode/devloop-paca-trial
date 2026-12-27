<!-- devloop-doc story=TRY-4 pr=2 tasks=2 -->
# TRY-4 · sum_durations adds several duration notations and returns the total as a notation

| Item | Value |
|---|---|
| Pull request | [#2](https://github.com/eunhyechoicode/devloop-paca-trial/pull/2) |
| Branch | `story/TRY-4-sum-durations` |
| Base commit | [`758d65b`](https://github.com/eunhyechoicode/devloop-paca-trial/commit/758d65b45ca140748be9dec5c251e2d45b4c7eb1) |
| Started | 2026-12-27 06:20:09 UTC |
| Work items | 2 |
| Team | conductor: Claude Fable 5.2 · developer: Claude Opus 5.6 medium · developer_hard: Claude Opus 5.6 xhigh · reviewer: GPT-6.3-Astra medium · reviewer_hard: GPT-6.3-Astra high · filter: Claude Sonnet 5.6 low · filter_hard: Claude Opus 5.6 medium |

## Why

`durations.py`를 쓰는 개발자는 `"1:05"`, `"1:01:05"` 같은 시간 표기 여러 개의 합계가 필요할 때, 지금은 하나씩 `parse_duration`으로 초로 바꾸고 더한 뒤 다시 `format_seconds`로 바꿔야 한다. 같은 모듈에 `sum_durations`를 더해, 시간 표기의 목록을 넘기면 합계를 같은 표기로 바로 받을 수 있게 한다.

## Acceptance criteria

- `durations.py`에서 `sum_durations`를 import할 수 있고, `sum_durations(["1:05", "0:55"])`는 문자열 `"2:00"`을 돌려준다.
- 합계가 한 시간 이상이면 `H:MM:SS`로 돌려준다: `sum_durations(["59:30", "0:30"])`은 `"1:00:00"`이다.
- `M:SS`와 `H:MM:SS`를 섞어 넘길 수 있다: `sum_durations(["1:01:05", "2:55"])`는 `"1:04:00"`이다.
- 표기가 하나뿐이면 그 값을 그대로 돌려준다: `sum_durations(["1:01:05"])`는 `"1:01:05"`이다.
- 빈 목록의 합계는 0초다: `sum_durations([])`는 `"0:00"`이다.
- 목록 안에 `parse_duration`이 거절하는 표기가 하나라도 있으면 `ValueError`가 난다: `sum_durations(["1:05", "abc"])`는 `ValueError`를 낸다.
- 리스트뿐 아니라 튜플이나 제너레이터 같은 반복 가능한 값도 받는다: `sum_durations(("1:05", "0:55"))`는 `"2:00"`이다.
- 위 항목의 테스트가 `tests/test_durations.py`에 있고, `python3 -m unittest discover -s tests`가 모두 통과한다.
- `format_seconds`, `parse_duration`과 기존 테스트는 바뀌지 않는다.

## Work items

| Key | Type | Summary | Done by | Last commit | Fix rounds | Review | Filter |
|---|---|---|---|---|---|---|---|
| [TRY-5](TRY-5.md) | Task | sum_durations returns the total of a list of duration notations as a notation | AI, normal lane | [`beb99e5`](https://github.com/eunhyechoicode/devloop-paca-trial/commit/beb99e562464bc718311fbe3b86aa0d6ea93de49) | 0 | PASS | PASS |
| [TRY-6](TRY-6.md) | Task | sum_durations at its edges: one notation, an empty list, a rejected notation, an iterable that is no list | AI, normal lane | [`02f2b23`](https://github.com/eunhyechoicode/devloop-paca-trial/commit/02f2b23e8d65398e4d2cb92f3aed3e1a69063d68) | 0 | PASS | PASS |

## Found in review

The reviews found nothing to report.

## Pull request

The build and test, the acceptance review and the merge happen on the pull request after this page is written; their results are on the pull request and on the board.
