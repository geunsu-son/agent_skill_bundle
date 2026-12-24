---
name: correct
description: /correct 명시 호출 또는 PM 내부 단계에서 반복 실수의 구조적 방지.
disable-model-invocation: true
---

# correct

먼저 [공통 계약](../pm-workflow/worker.md)을 적용한다.

실수의 최소 재현과 최초 허용 경계를 찾는다. 타입, 구조, lint, 회귀 테스트 중 가장 이른 차단책을 고른다. 위임된 경우만 적용하고 잘못된 입력은 막되 정상 입력이 유지되는지 확인한다.
