---
name: blast-radius
description: /blast-radius 명시 호출 또는 PM 내부 단계에서 diff 바깥의 파손 확인.
disable-model-invocation: true
---

# blast-radius

먼저 [공통 계약](../pm-workflow/worker.md)을 적용한다.

작은 변경도 호출자, 간접 소비자, 저장 데이터와 이전 버전까지 역추적한다. 크거나 넓으면 arena로 서로 다른 파손 가설을 경쟁시킨다. 가장 위험한 반례를 실행하고 안전에 필요한 사실 한 가지를 독립 근거로 증명한다. 실패하거나 근거가 없으면 영향 대상과 미확인 조건을 남긴다.
