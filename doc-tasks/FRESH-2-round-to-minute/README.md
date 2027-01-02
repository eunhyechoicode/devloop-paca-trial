<!-- devloop-doc story=FRESH-2 pr=7 tasks=2 -->
# FRESH-2 · durations.py의 round_to_minute(text)가 시간 표기를 가장 가까운 분으로 반올림해 돌려준다

| Item | Value |
|---|---|
| Pull request | [#7](https://github.com/eunhyechoicode/devloop-paca-trial/pull/7) |
| Branch | `story/FRESH-2-round-to-minute` |
| Base commit | [`348dc7d`](https://github.com/eunhyechoicode/devloop-paca-trial/commit/348dc7ddf86922884fbed4dba4ee8b1b5a897724) |
| Started | 2027-01-02 11:23:24 UTC |
| Work items | 2 |
| Team | fresh-conductor: Claude Fable 5.2 · fresh-developer: Claude Opus 5.6 medium · fresh-developer-hard: Claude Opus 5.6 xhigh · fresh-reviewer: Claude Opus 5.6 medium · fresh-reviewer-hard: Claude Opus 5.6 high · fresh-filter: Claude Sonnet 5.6 low · fresh-filter-hard: Claude Opus 5.6 medium |

## Why

`durations.py`를 쓰는 사람은 "1:29" 같은 시간 표기를 초 단위 없이 분 단위로 보고 싶을 때가 있다. 지금은 표기를 가장 가까운 분으로 맞춰 주는 함수가 없어서 직접 초로 바꿔 계산해야 한다. `round_to_minute(text)`를 추가해 표기를 받아 가장 가까운 분으로 반올림한 표기를 돌려준다.

## Acceptance criteria

- `round_to_minute("1:29")`는 `"1:00"`을 돌려준다.
- `round_to_minute("1:30")`은 `"2:00"`을 돌려준다. 정확히 30초는 올린다.
- `round_to_minute("1:00")`은 `"1:00"`을 돌려준다. 이미 분에 맞는 표기는 그대로다.
- `round_to_minute("0:29")`는 `"0:00"`을, `round_to_minute("0:30")`은 `"1:00"`을 돌려준다.
- `round_to_minute("1:01:29")`는 `"1:01:00"`을, `round_to_minute("1:01:30")`은 `"1:02:00"`을 돌려준다. H:MM:SS 표기도 받는다.
- `round_to_minute("59:30")`은 `"1:00:00"`을 돌려준다. 결과 표기는 `format_seconds`가 쓰는 것과 같다.
- `parse_duration`이 거부하는 표기, 예를 들어 `""`, `"65"`, `"abc"`, `"1:60"`, `"1:5"`, `" 1:05"`는 `round_to_minute`에서도 `ValueError`를 일으킨다.
- `tests/test_durations.py`에 위 경우들의 테스트가 있고 `python3 -m unittest discover -s tests`가 통과한다.

## Work items

| Key | Type | Summary | Done by | Last commit | Fix rounds | Review | Filter |
|---|---|---|---|---|---|---|---|
| [FRESH-5](FRESH-5.md) | Task | round_to_minute(text) rounds a notation to the nearest minute, with its tests | AI, normal lane | [`95b5918`](https://github.com/eunhyechoicode/devloop-paca-trial/commit/95b59188b264de141941d440ebe79d2855ad8adf) | 0 | PASS | PASS |
| [FRESH-6](FRESH-6.md) | Task | round_to_minute raises ValueError for every notation that parse_duration rejects, with its tests | AI, normal lane | [`a8c0298`](https://github.com/eunhyechoicode/devloop-paca-trial/commit/a8c0298f6291136f11992980f8cfac377a629319) | 0 | PASS | PASS |

## Found in review

The reviews found nothing to report.

## Pull request

The build and test, the acceptance review and the merge happen on the pull request after this page is written; their results are on the pull request and on the board.
