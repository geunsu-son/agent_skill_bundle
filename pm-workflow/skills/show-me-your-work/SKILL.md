---
name: show-me-your-work
description: /show-me-your-work 명시 호출 또는 PM 내부 단계에서 장기 작업의 결정 기록.
disable-model-invocation: true
---

# show-me-your-work

먼저 [공통 계약](../pm-workflow/worker.md)을 적용한다.

결정 하나마다 무엇을 선택했는지, 이유, 근거 위치, 결과를 탭으로 구분한 TSV 행으로 남긴다. 기본은 로컬이며 쓰기 권한이 없으면 대화로 반환한다. 비밀값은 제외하고 최종 인계에 주요 전환점과 기록 위치를 붙인다.
