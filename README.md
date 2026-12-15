# Agent Skill Bundle

AI와 함께 개발하다가 불편했던 점과 반복해서 내린 지시를 기록하는 개인 아이디어 연구소입니다.
기록한 아이디어를 에이전트 스킬과 플러그인으로 만들어 실제 작업에 써 봅니다.
쓰기 쉽고 첫 사용부터 차이를 느낄 수 있는지 확인한 뒤, 효과가 검증되면 독립 저장소로 분리합니다.

## 자료 찾기

- [ideas](ideas/) · 불편했던 점과 해결 아이디어
- [research](research/) · 사례 조사와 설계 근거
- [experiments](experiments/) · 실험 중인 번들과 예제
- [skills](skills/) · 개별 스킬 원본과 설치 경로
- [plugins](plugins/) · 플러그인 구성과 독립 저장소 분리 기준

## Bundle Catalog로 Cursor 프로젝트에 연결

현재 공식 지원 환경은 Cursor입니다. [번들 목록](workshop-kit/catalog.md)을 보고 대상 프로젝트에서 에이전트에게 이렇게 요청하세요.

```text
이 프로젝트에 Agent Skill Bundle을 연결해 줘.
번들 소스: https://github.com/geunsu-son/agent_skill_bundle
Bundle Catalog gate를 먼저 설치하거나 보완하고 audit-installed-bundles로 설치 상태를 확인해 줘.
이번 연결 때만 추가할 번들을 물어보고, 내가 고른 번들만 설치한 뒤 설치 기록과 실제 파일을 대조해 줘.
```

[설치·업데이트 절차](skills/manage-agent-bundles/SKILL.md) · [번들 사용 예시](research/agent-guidelines-handoff.md) · [관리 도구](workshop-kit/)

수정은 [기본 규칙](core/user-rule/), [정식 번들](bundles/) 등 원본에 먼저 반영하고 검증한 뒤 [활성 설정](.cursor/)에 동기화합니다.
