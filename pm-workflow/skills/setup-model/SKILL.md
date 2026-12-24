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
| feature, refactoring | Cursor composer-2.5, Fast OFF |
| bug-fix | Cursor composer-2.5, Fast OFF |
| perf-issue | Cursor composer-2.5, Fast OFF |
| hillclimb | Cursor composer-2.5, Fast OFF |
| judgment and prose | Codex gpt-6-luna medium, Fast OFF |
| arena runners | Composer 기본 후보와 Codex gpt-6-luna 후보, Fast OFF; 작업당 후보 실행 최대 2회 |
| arena cross-judge pool | 심사 대상 작성자가 아닌 심사자; 다른 제공자가 설정·사용 가능하면 우선, Fast OFF |
| swarm workers | Cursor composer-2.5, Fast OFF; 조건부 역할 |
| interrogate reviewers | 대상 변경 작성자가 아닌 검토자 정확히 1개; 다른 제공자가 설정·사용 가능하면 우선, Fast OFF |

2. 예산 기본값은 small이다. 코딩 역할(feature/refactoring, bug-fix, perf-issue, hillclimb, swarm workers)은 Cursor composer-2.5이며 Fast OFF다. judgment and prose는 Codex gpt-6-luna medium이며 Fast OFF다. Composer에는 effort 설정이 없다. 누락 역할은 Codex gpt-6-luna medium을 기본으로 하고 Codex 런타임을 사용할 수 없으면 Composer를 사용한다. Fast를 지원하는 모든 모델에서 Fast OFF를 적용한다. 위 모델의 실제 실행 가능 여부, 계정별 제공 여부 및 실제 가격은 검증되지 않았으며 확인된 사실처럼 표시하지 않는다.
3. Arena runners는 Composer를 주 후보, Codex gpt-6-luna를 추가 후보로 두며 작업 하나당 후보 실행을 최대 2회로 제한한다. cross-judge는 부모가 아니라 심사 대상 변경의 작성자를 기준으로 독립성을 확인한다. interrogate reviewers는 대상 변경을 작성하지 않은 정확히 1개를 선택하고, 다른 제공자가 설정·사용 가능하면 우선한다. 다른 제공자를 쓸 수 없더라도 작성자가 아닌 리뷰어가 설정되어 있으면 사용하고 그 제약을 보고한다. 작성자만 가능하면 리뷰어로 대체하지 말고 독립 판정 불가를 보고한다. Fast OFF를 유지한다. swarm workers는 조건부로만 사용한다. 현재 설정 형식에 팬아웃 제한을 표현하는 방식이 문서화되어 있을 때에만 1–2로 줄인다. 그렇지 않으면 스키마를 새로 가정하거나 만들지 말고 비용 노출이 남는다고 명시한다.
4. effort 설정을 지원하는 모델에 한해 예산 small은 effort medium으로 매핑한다. Composer처럼 effort 설정이 없는 모델에는 이 매핑을 적용하거나 비슷한 설정이 있는 것처럼 표현하지 않는다. 예산은 과금 상한이나 가격 보장이 아니다. 실제 가격과 비용은 확인되지 않았음을 명시한다.
5. 재실행 때 버전과 알려진 기본값이 일치하는 항목만 새 기본값으로 교체한다. 확인된 은퇴 역할만 삭제한다. 직접 선택한 모델·목록·수준·별칭은 보존하고 출처가 불명확하면 표시해 확인한다. 변경 전후와 누락 시 적용 대상을 보여 준다.
6. 유효한 선택만 해당 봇 파일에 반영한다. 동시 변경 시 다시 읽고 사용자 선택을 보존한다. 저장한 표를 다시 대조하고 새 세션·새 배정부터 적용됨을 알린다. 기존 실행은 바꾸지 않는다.
