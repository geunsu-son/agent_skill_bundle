---
name: no-prose
description: /no-prose 명시 호출 또는 PM 내부 단계에서 에이전트 지침의 제거 실험.
disable-model-invocation: true
---

# no-prose

먼저 [공통 계약](../pm-workflow/worker.md)을 적용한다.

강제 가능한 문장을 코드·타입·검사로 옮길 후보로 분류한다. 남은 지침은 하나씩 제거한 버전과 원본을 같은 사례로 익명 비교한다. 결과 차이와 위험을 기록하고 근거가 부족한 삭제는 보류한다.
