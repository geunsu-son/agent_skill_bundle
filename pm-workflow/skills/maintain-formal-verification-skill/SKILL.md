---
name: maintain-formal-verification-skill
description: /maintain-formal-verification-skill 명시 호출 또는 PM 내부 단계에서 정형 검증 절차 갱신.
disable-model-invocation: true
---

# maintain-formal-verification-skill

먼저 [공통 계약](../pm-workflow/worker.md)을 적용한다.

변경된 계약을 모델의 전이·정리와 대응시킨다. 이전 반례를 보존하고 모델과 실행 지침을 함께 갱신한다. 검사 범위 축소, 빠진 불변식과 미완성 증명을 확인하고 재실행 결과를 구분한다.
