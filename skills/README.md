# 개별 스킬

각 스킬의 원본은 `skills/<name>/SKILL.md`입니다. [카탈로그](../workshop-kit/catalog.md)에서 선택한 관리 규칙과 함께 Cursor 프로젝트의 `.cursor/skills/<name>/SKILL.md`로 복사합니다.

| 스킬 | 역할 |
|---|---|
| [audit-installed-bundles](audit-installed-bundles/SKILL.md) | 설치 상태 조사 |
| [manage-agent-bundles](manage-agent-bundles/SKILL.md) | 설치·갱신·제거 |
| [report-bundle-feedback](report-bundle-feedback/SKILL.md) | 피드백 초안과 전송 승인 |
| [idea-to-agent-artifact](idea-to-agent-artifact/SKILL.md) | 아이디어를 작업 절차로 구체화 |

앞의 세 개는 Bundle Catalog와, 마지막은 Agent Skill Workshop과 함께 사용합니다.
정식 번들 전용 스킬은 [bundles](../bundles/)의 `<bundle>/cursor/.cursor/skills/`에, 실험 전용 스킬은 [experiments](../experiments/)의 `<bundle>/skills/`에 관련 규칙과 함께 둡니다.
