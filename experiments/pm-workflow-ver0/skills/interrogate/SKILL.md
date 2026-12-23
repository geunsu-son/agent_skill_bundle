---
name: interrogate
description: /interrogate 명시 호출 또는 PM 내부 단계에서 논쟁이 남은 설계의 shipping 전 적대 검토.
disable-model-invocation: true
---

# interrogate

먼저 [공통 계약](../pm-workflow/worker.md)을 적용한다.

merge base부터 대상 head까지 diff와 깨뜨릴 가정을 확정한다. interrogate reviewers가 독립적으로 반례를 실행하게 한다. 수정하지 않는다. arena의 C/D/E인 교차 심사·base 선정·결합을 수행하지 않는다. 위치, 재현 방법, 기대와 관찰이 있는 실행 증거만 발견으로 채택하고 미시험 구간을 따로 기록한다.
