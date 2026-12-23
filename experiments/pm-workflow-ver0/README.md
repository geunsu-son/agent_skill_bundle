# PM 공용 스킬 초안

Item 121 최신 설명(2026-12-23 열람)과 [pstack 0.15.51](https://github.com/cursor/plugins/tree/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack)을 기준으로 작성했다. 실험 단계이며 설치·호출 검증 전이다.

- [pm-workflow](skills/pm-workflow/SKILL.md)에서 [경로표](skills/pm-workflow/playbooks/index.md), [원칙](skills/pm-workflow/principles.md), [워커 계약](skills/pm-workflow/worker.md)을 읽는다. 하위 스킬은 같은 skills 디렉터리의 형제다. 디렉터리 관계를 보존해야 한다.
- [pm-help](skills/pm-help/SKILL.md)는 안내 전용, [setup-model](skills/setup-model/SKILL.md)은 사용자 직접 설정 전용이다.
- TypeScript 작업에만 환경에 있는 typescript-best-practices를 연결 대상으로 검토한다. ketchup-video, automate-me, make-bot-ui는 환경 의존 선택 항목으로 공용 초안에서 제외했다.

## 구현 전 Blindspot 검토

[저장소 배치 기준](../../skills/README.md)에 따라 실험 전용 형제 스킬로 묶었다. [Blindspot](../../plugins/blindspot/skills/blindspot/SKILL.md)의 기존 경로·예외 대조를 적용했다. 직접 호출은 각 스킬 이름으로 제한하며 배정과 리뷰를 따로 자동 호출하지 않는다.

- [design-protocol](../../bundles/agent-thinking-guidelines/cursor/.cursor/skills/design-protocol/SKILL.md)의 제약·대안·재사용 점검은 architect에 활용한다. 구조 승인 대기는 PM 공통 게이트로 추가하지 않는다. 해당 규칙이 실제 적용되는 환경은 기존 제한을 유지한다.
- [pull-request](../../bundles/core-user-rule/cursor/.cursor/skills/pull-request/SKILL.md)의 중복 PR·템플릿 확인과 [idea-to-agent-artifact](../../skills/idea-to-agent-artifact/SKILL.md)의 산출물 선택을 사용 가능한 경우 재사용한다. 별도 설치나 복제는 하지 않는다.
- 기존 프로젝트 verify-*를 먼저 찾는다. arena의 후보 심사, interrogate의 반례 검토, shipping의 비작성자 독립 판정은 근거와 종료 조건이 달라 대체할 수 없다.

## 연동 전 확인 사항

공용 원본은 C:/dev/agent_skill_bundle로 계획한다. LABS-SON과 HOME_PC가 Git 동기화 후 각 PC 원본을 로컬에서 공유하는 방식이다. HOME_PC 수신·연결, 공통 정책 반영, setup-bot 파일 경로·스키마·구버전 식별표, Cursor Task의 Orca Worker 및 Item 매핑은 미확정 또는 미실행이다. 연결 전에는 파일 위치나 배정 명령을 추정하지 않는다. Cursor 밖 Codex·Antigravity·Claude Code·Orca Bot의 자동 호출 차단, 형제 참조, 실제 모델 ID·비용·Fast OFF·가용성, 직접 호출과 종료 경계는 추후 검증 대상이다.
