# PM Workflow

PM 작업의 목적에 맞는 계획·실행·검증 절차를 선택하는 스킬 단위입니다. Item 121과 pstack 0.15.51을 참고해 작성한 초안이며, 설치·호출·실제 Orca 실행은 검증 전입니다.

- [pm-workflow](skills/pm-workflow/SKILL.md)에서 [경로표](skills/pm-workflow/playbooks/index.md), [원칙](skills/pm-workflow/principles.md), [워커 계약](skills/pm-workflow/worker.md)을 읽습니다. 내부 참조를 유지하려면 `skills/` 아래 형제 스킬과 하위 자료의 디렉터리 관계를 보존합니다.
- 형제 스킬을 서로 참조하므로 PM Workflow를 사용할 때는 의존하는 스킬도 대상 프로젝트의 `.cursor/skills/`에 연결해야 합니다. 전체 단위를 연결하면 모든 내부 참조를 함께 사용할 수 있습니다.
- [pm-help](skills/pm-help/SKILL.md)는 안내 전용이고, [setup-model](skills/setup-model/SKILL.md)은 사용자가 직접 호출하는 설정 전용 스킬입니다.
- 다른 스킬이나 로컬 `verify-*` 절차는 대상 환경에 존재할 때만 선택적으로 재사용합니다. 해당 도구가 없어도 이 단위의 절차로 수행할 수 있어야 합니다.
- 각 스킬은 직접 호출을 기준으로 하며 배정과 리뷰를 별도로 자동 호출하지 않습니다. 후보 심사, 반례 검토, 비작성자 독립 판정은 서로 다른 종료 조건을 유지합니다.

## 설계와 검증 상태

[Blindspot](../blindspot/skills/blindspot/SKILL.md)로 기존 경로와 예외를 대조했습니다. `architect`에는 제약·대안·재사용·예외를 확인하는 자체 점검이 있어 별도 design-protocol 파일을 필요로 하지 않습니다. PR 작성이나 산출물 선택을 돕는 외부 절차는 설치된 경우에만 선택적으로 활용하며, 없으면 이 단위에서 직접 확인합니다.

실제 Orca 호출, 형제 스킬 간 참조, 환경별 모델 설정과 종료 경계는 검증 대상으로 남아 있습니다. 확정되지 않은 경로나 배정 명령은 추정하지 않습니다.
