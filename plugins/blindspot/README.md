# Blindspot

요청 뒤에 매번 “빠뜨린 게 있으면 하나씩 쉽게 설명하고 추천해 줘”를 붙이는 대신 `/blindspot`을 한 번 씁니다. 기존 코드와 테스트로 답할 수 있는 건 먼저 확인하고, 결과가 달라지는 결정만 묻습니다.

## Cursor에서 바로 쓰기

1. 이 폴더의 [skills/blindspot](skills/blindspot/) 폴더를 대상 프로젝트의 `.cursor/skills/` 아래로 복사합니다. 최종 경로는 `.cursor/skills/blindspot/SKILL.md`입니다. 같은 이름이 있다면 먼저 내용을 비교하세요.
2. Cursor에서 프로젝트를 다시 열고 Agent 채팅에 `/`를 입력해 `blindspot`을 선택합니다. 아래처럼 요청을 붙이거나, 같은 대화에서 직전 요청 뒤에 `/blindspot`만 보내세요.

> **나**　/blindspot 주문 내역 CSV에 취소 주문도 넣을지 검토해 줘.
>
> **Agent**　10건 중 2건이 취소됐다면 A는 8건만 보여 합산이 쉽지만 취소 기록이 빠져요. B는 상태와 함께 10건을 보여 이력을 보존하지만 합산 전 필터가 필요해요. 이력 확인용이라면 B를 추천해요. 다른 방식도 괜찮아요. 어떻게 담을까요?

이해가 안 되면 `eli5`라고 답하세요. 같은 선택을 더 쉽게 설명합니다. 결정할 게 없으면 바로 요약하고, 구현까지 요청한 경우에만 합의한 범위에서 수정합니다.

## 패키지와 검증

위 방법은 [스킬](skills/blindspot/SKILL.md)만 설치합니다. 독립 플러그인으로 분리할 때는 [매니페스트](.cursor-plugin/plugin.json)를 포함한 이 폴더 전체를 저장소 루트로 사용합니다. 추가 실행 의존성은 없습니다.

현재 검증 중인 초안입니다. [재현 사례와 테스트 명령](tests/cases.md)으로 확인하세요. 공식 자료는 [Cursor 단일 플러그인 템플릿](https://github.com/cursor/plugin-template), [플러그인 구조](https://cursor.com/docs/plugins/building), [스킬 위치와 호출](https://cursor.com/docs/skills)을 참고하세요.
