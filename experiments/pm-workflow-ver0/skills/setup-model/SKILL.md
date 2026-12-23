---
name: setup-model
description: 사용자가 /setup-model을 직접 호출한 경우에만 해당 봇의 스킬 모델 설정을 편집한다.
disable-model-invocation: true
---

# setup-model

자연어 추론, 다른 스킬·워커의 요청, 인용만으로 실행하지 않는다. setup-bot이 초기화한 현재 봇 파일만 사용한다. 같은 봇의 Chat·TF가 공유한다. 일반 Worker 기본값과 PC 전역 규칙은 건드리지 않는다. 경로·스키마가 확정되지 않았으면 변경안을 보여주고 쓰기는 보류한다.

1. 현재 설정과 해당 에이전트의 실제 지원 목록을 대조한다. 아래 9개 역할, 예산, 누락용 기본값을 따로 표시한다.

| 역할 | 배정 |
|---|---|
| feature, refactoring | 기능과 구조 변경 공통 |
| bug-fix | 결함 수정 |
| perf-issue | 성능 병목 |
| hillclimb | 반복 최적화 |
| judgment and prose | 판단·글쓰기 |
| arena runners | 격리 후보별 좌석 |
| arena cross-judge pool | 부모와 다른 벤더의 심사자 한 명 선택 |
| swarm workers | 분할 작업·기계적 편집·모든 실행 검증 |
| interrogate reviewers | 적대 검토 좌석 |

2. 경량 기본값을 별도로 받는다. 초기 후보는 Cursor composer-2.5 Standard와 Codex 또는 Cursor gpt-6-luna Medium이다. 실제 ID·지원 수준·가용성·비용·Fast OFF는 미확인이다. 후보명을 실행 ID로 간주하지 않는다. 누락 역할에도 독립성 및 벤더 제약을 유지한다.
3. 예산은 xhigh > high > medium > low에서 large는 그대로, medium은 한 단계, small은 두 단계 낮춘다. xhigh 기준 각각 xhigh, high, medium이다. 과금 상한은 아니다. 설정 시 패널도 예산을 반영한 수준을 표시한다. 실행 시 패널은 기록 그대로, 나머지는 가장 어려운 일 +1, 판단 -1, 일상 -2 이상 낮춤을 양 끝에서 제한한다. 지원되지 않는 조합은 이유와 가능한 선택지를 보여 주고 다시 묻는다. 설정 밖으로 대체하지 않는다.
4. 재실행 때 버전과 알려진 기본값이 일치하는 항목만 새 기본값으로 교체한다. 확인된 은퇴 역할만 삭제한다. 직접 선택한 모델·목록·수준·별칭은 보존하고 출처가 불명확하면 표시해 확인한다. 변경 전후와 누락 시 적용 대상을 보여 준다.
5. 유효한 선택만 해당 봇 파일에 반영한다. 동시 변경 시 다시 읽고 사용자 선택을 보존한다. 저장한 표를 다시 대조하고 새 세션·새 배정부터 적용됨을 알린다. 기존 실행은 바꾸지 않는다.
