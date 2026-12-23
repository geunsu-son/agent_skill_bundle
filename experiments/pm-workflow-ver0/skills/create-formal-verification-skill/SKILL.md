---
name: create-formal-verification-skill
description: /create-formal-verification-skill 명시 호출 또는 PM 내부 단계에서 정형 검증 절차 작성.
disable-model-invocation: true
---

# create-formal-verification-skill

먼저 [공통 계약](../pm-workflow/worker.md)을 적용한다.

동시성·상태 전이는 TLA+와 TLC, 정리 증명은 Lean 4 등 프로젝트 도구를 우선한다. 코드와 변수의 대응, 초기 조건, 전이, 불변식, 가정과 유한 범위를 명시한다. 실행법과 반례 읽는 법을 verify-*에 담고 statechart로 검토한다.
