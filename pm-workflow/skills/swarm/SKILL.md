---
name: swarm
description: /swarm 명시 호출 또는 PM 내부 단계에서 독립 작업 분산과 검증.
disable-model-invocation: true
---

# swarm

먼저 [공통 계약](../pm-workflow/worker.md)을 적용한다.

서로 다른 구간 분할, 동일 브리프 레이스, 구간별 레이스 혼합 중 선택한다. 레이스 전에 first pass(첫 유효 통과), rank all(전원 순위), best-of(최선 선택)를 선언한다. 공유 쓰기를 분리하고 각자 대상 SHA와 방법을 명시하게 한다.

결과별로 PASS(근거 충족), ISSUES(재현 문제), BLOCKED(진행 불가)와 관찰값을 받는다. SHA 또는 방법이 빠지면 해당 작업을 한 번 다시 수행시킨다. 재누락은 gap으로 남기고 통과시키지 않는다. 구간별 누락과 상충을 원자료로 대조한다.
