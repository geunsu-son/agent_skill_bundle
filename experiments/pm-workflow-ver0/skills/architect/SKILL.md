---
name: architect
description: /architect 명시 호출 또는 PM 내부 단계에서 구현 전 구조 선택.
disable-model-invocation: true
---

# architect

먼저 [공통 계약](../pm-workflow/worker.md)을 적용한다.

함수 경계를 넘으면 입출력, 상태 소유권, 실패 복구 방식이 서로 다른 두 구조를 그린다. 기존 design-protocol의 제약·재사용·예외 점검 항목을 활용한다. 비용과 되돌리기 난이도를 비교한다. 크거나 다툼 있는 설계는 arena로 넘긴다. feature에 유효한 구현안이 여럿이면 반드시 arena를 적용한다. 채택 경계와 기각 이유를 남긴다.
