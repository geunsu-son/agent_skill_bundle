---
name: tdd
description: /tdd 명시 호출 또는 PM 내부 단계에서 동작 중심 회귀 방지.
disable-model-invocation: true
---

# tdd

먼저 [공통 계약](../pm-workflow/worker.md)을 적용한다.

공개 경계에서 기대 동작 하나를 표현한다. 의도한 이유로 실패하는지 확인하고 최소 구현으로 통과시킨다. 같은 검사를 유지한 채 구조를 정리한다. 실제 사용자 표면 검증은 따로 남긴다.
