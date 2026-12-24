---
name: figure-it-out
description: /figure-it-out 명시 호출 또는 PM 내부 단계에서 복합 과제의 실행 절차 설계.
disable-model-invocation: true
---

# figure-it-out

먼저 [공통 계약](../pm-workflow/worker.md)을 적용한다.

목표, 종료 판정, 불변식과 위험을 고정한다. 검증 가능한 단위마다 담당자·입력·검증 표면·복구법을 정한다. 되돌리기 어려운 설계 선택은 arena를 쓰되 확정한 설계를 다시 arena에 올리지 않는다. 우회가 반복되면 architect로 경계부터 재검토한다.

단위별 실행과 증거를 show-me-your-work에 기록한다. 마지막에 실제 결과를 목표와 대조해 VERIFIED, NOT VERIFIED 또는 INCONCLUSIVE로 판정하고 미결 조건을 인계한다.
