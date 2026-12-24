---
name: interrogate
description: /interrogate 명시 호출 또는 PM 내부 단계에서 논쟁이 남은 설계의 shipping 전 적대 검토.
disable-model-invocation: true
---

# interrogate

먼저 [공통 계약](../pm-workflow/worker.md)을 적용한다.

merge base부터 대상 head까지 diff와 작성자를 확정한다. interrogate reviewers는 대상 변경을 작성하지 않은 정확히 한 리뷰어로 고른다. 다른 제공자가 설정·사용 가능하면 우선한다. 그렇지 않으면 작성자가 아닌 설정된 리뷰어를 쓰고 그 제공자 제약을 보고한다. 작성자만 가능하면 리뷰어로 대체하지 말고 독립 판정을 보류한다. 대상 브랜치는 수정하지 않는다. 반례 실행으로 파일 변경이 필요하면 격리된 복사본에서 수행하고 대상 SHA를 기록한다. 리뷰어는 코드 변경을 하지 않는다. arena의 C/D/E인 교차 심사·base 선정·결합을 수행하지 않는다. 위치, 재현 방법, 기대와 관찰이 있는 실행 증거만 발견으로 채택하고 미시험 구간을 따로 기록한다.
