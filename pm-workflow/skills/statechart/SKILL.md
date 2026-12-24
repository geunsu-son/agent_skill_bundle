---
name: statechart
description: /statechart 명시 호출 또는 PM 내부 단계에서 정형 모델 검사와 상태도.
disable-model-invocation: true
---

# statechart

먼저 [공통 계약](../pm-workflow/worker.md)을 적용한다.

실제 모델과 설정을 식별한다. TLA+는 TLC로 검사해 가장 짧은 반례 경로를, Lean 4는 증명 검사와 남은 가정을 기록한다. 실제 상태·전이 또는 증명 의존성을 Mermaid로 그리고 한글로 해설한다. 실행할 수 없으면 그림과 검증 여부를 분리한다.
