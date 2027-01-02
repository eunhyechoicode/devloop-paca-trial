<!-- devloop-doc story=FRESH-1 pr=6 tasks=2 -->
# FRESH-1 · is_duration tells whether a text is a duration notation

| Item | Value |
|---|---|
| Pull request | [#6](https://github.com/eunhyechoicode/devloop-paca-trial/pull/6) |
| Branch | `story/FRESH-1-is-duration` |
| Base commit | [`4400b39`](https://github.com/eunhyechoicode/devloop-paca-trial/commit/4400b390e10d626e3895d138b7a93066994f8eaf) |
| Started | 2027-01-02 10:54:42 UTC |
| Work items | 2 |
| Team | fresh-conductor: Claude Fable 5.2 · fresh-developer: Claude Opus 5.6 medium · fresh-developer-hard: Claude Opus 5.6 xhigh · fresh-reviewer: Claude Opus 5.6 medium · fresh-reviewer-hard: Claude Opus 5.6 high · fresh-filter: Claude Sonnet 5.6 low · fresh-filter-hard: Claude Opus 5.6 medium |

## Why

Durations.py를 쓰는 사람이 시간 표기를 계산에 넘기기 전에, 그 표기를 쓸 수 있는지 예외 없이 확인할 수 있게 한다. 새 함수 is_duration(text)가 True나 False로 답한다.

## Acceptance criteria

- durations.py의 is_duration("1:05")와 is_duration("1:01:05")는 True를 돌려준다.
- parse_duration이 받아들이지 않는 글자는 False다: is_duration("abc"), is_duration(""), is_duration("1:75")가 그렇고, 예외는 나지 않는다.
- tests/test_durations.py에 위 두 항목의 테스트가 있고, python3 -m unittest discover -s tests가 통과한다.

## Work items

| Key | Type | Summary | Done by | Last commit | Fix rounds | Review | Filter |
|---|---|---|---|---|---|---|---|
| [FRESH-3](FRESH-3.md) | Task | Refresh the tool section of AGENTS.md | AI, normal lane | [`6c71fcc`](https://github.com/eunhyechoicode/devloop-paca-trial/commit/6c71fcc445532f9c90aed6f7ec83a5d3c34f3663) | 0 | PASS | PASS |
| [FRESH-4](FRESH-4.md) | Task | is_duration(text) answers True or False, with its tests | AI, normal lane | [`2492a78`](https://github.com/eunhyechoicode/devloop-paca-trial/commit/2492a78843197a10d559036576688319c14cb16b) | 0 | PASS | PASS |

## Found in review

| Where | Review | Severity | Finding | Outcome |
|---|---|---|---|---|
| [FRESH-4](FRESH-4.md) | Review on `2492a78` | nit | durations.py:28 — the docstring gives two examples but not the rule | noted; did not block |

## Pull request

The build and test, the acceptance review and the merge happen on the pull request after this page is written; their results are on the pull request and on the board.
