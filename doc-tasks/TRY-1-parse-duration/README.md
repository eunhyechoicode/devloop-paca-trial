<!-- devloop-doc story=TRY-1 pr=1 tasks=2 -->
# TRY-1 · parse_duration turns "1:01:05" style durations back into seconds

| Item | Value |
|---|---|
| Pull request | [#1](https://github.com/eunhyechoicode/devloop-paca-trial/pull/1) |
| Branch | `story/TRY-1-parse-duration` |
| Base commit | [`4faa47d`](https://github.com/eunhyechoicode/devloop-paca-trial/commit/4faa47d7c61e6d9f97735f47a8cb8b62724a487d) |
| Started | 2026-12-27 05:55:21 UTC |
| Work items | 2 |
| Team | conductor: Claude Fable 5.2 · developer: Claude Opus 5.6 medium · developer_hard: Claude Opus 5.6 xhigh · reviewer: GPT-6.3-Astra medium · reviewer_hard: GPT-6.3-Astra high · filter: Claude Sonnet 5.6 low · filter_hard: Claude Opus 5.6 medium |

## Why

`durations.py`를 쓰는 개발자는 `format_seconds`로 초를 `"1:01:05"` 같은 표기로 바꿀 수 있지만, 그 표기를 다시 초로 되돌릴 방법이 없다. 같은 모듈에 역방향 함수 `parse_duration`을 더해, 표시된 시간을 직접 쪼개어 계산하지 않고도 숫자로 읽어 들일 수 있게 한다.

## Acceptance criteria

- `durations.py`에서 `parse_duration`을 import할 수 있고, `parse_duration("1:05")`는 정수 `65`를 돌려준다.
- `parse_duration("1:01:05")`는 정수 `3665`를 돌려준다.
- `parse_duration("0:00")`은 정수 `0`을 돌려준다.
- `0`, `59`, `60`, `3599`, `3600`, `86399`, `90000` 각각의 값 `n`에 대해 `parse_duration(format_seconds(n))`이 `n`과 같다.
- 맨 앞 자리는 60 이상이어도 받아들여, `parse_duration("75:00")`은 `4500`을, `parse_duration("25:00:00")`은 `90000`을 돌려준다.
- 맨 앞이 아닌 자리가 60 이상이면 `ValueError`를 내며, `parse_duration("1:60")`과 `parse_duration("1:75:00")`이 그 예다.
- 맨 앞이 아닌 자리가 두 자리 숫자가 아니면 `ValueError`를 내며, `parse_duration("1:5")`가 그 예다.
- 빈 문자열, `"65"`, `"1:02:03:04"`, `"a:05"`, `"-1:05"`, `"1:05.5"`는 모두 `ValueError`를 낸다.
- `tests/test_durations.py`에 위 항목을 다루는 테스트가 있고, `python3 -m unittest discover -s tests`가 기존 테스트를 포함해 모두 통과한다.
- `format_seconds`의 동작과 기존 테스트는 바뀌지 않는다.

## Work items

| Key | Type | Summary | Done by | Last commit | Fix rounds | Review | Filter |
|---|---|---|---|---|---|---|---|
| [TRY-2](TRY-2.md) | Task | parse_duration turns valid M:SS and H:MM:SS back into seconds | AI, normal lane | [`1da1325`](https://github.com/eunhyechoicode/devloop-paca-trial/commit/1da13257495093bf1429d5595a14970c865da1b3) | 0 | PASS | PASS |
| [TRY-3](TRY-3.md) | Task | parse_duration rejects malformed durations with ValueError | AI, normal lane | [`8044d17`](https://github.com/eunhyechoicode/devloop-paca-trial/commit/8044d17515552bf1a3f8b28a49c93d7b86a68e40) | 0 | PASS | PASS |

## Found in review

The reviews found nothing to report.

## Pull request

The build and test, the acceptance review and the merge happen on the pull request after this page is written; their results are on the pull request and on the board.
