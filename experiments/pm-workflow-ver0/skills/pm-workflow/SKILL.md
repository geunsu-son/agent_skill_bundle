---
name: pm-workflow
description: 사용자가 /pm-workflow를 명시한 작업만 총괄한다.
disable-model-invocation: true
---

# pm-workflow

사용자의 현재 명시 호출을 확인한다. 인용, 도움말 예시, 일반 업무 요청에는 시작하지 않는다. [공통 계약](worker.md)을 먼저 적용한다.

1. 첫 답변에서 목표와 최소 변경을 재진술하고 바로 진행한다. 요청한 종료점과 금지 사항을 기록한다.
2. [경로표](playbooks/index.md)에서 목적에 맞는 절차를 골라 해당 파일의 번호 단계를 실행 전 todo에 그대로 옮긴다. 조사·계획만 요청하면 그 산출물에서 끝낸다. 크고 횡단적이거나 무인 실행이거나 맞는 경로가 없으면 figure-it-out으로 분해해 각 단위에 적용한다.
3. [원칙](principles.md)을 해당 결정에 적용한다. 단계에서 지목한 하위 절차는 ../<이름>/SKILL.md를 읽고 현재 위임 안에서 수행한다. how·why를 일괄 실행하지 않는다. setup-model을 대신 실행하지 않는다.
4. 단계마다 근거와 판정을 todo에 붙인다. 다른 경로로 넘어갈 때도 종료점을 지킨다. 마지막에 결과, 선택 이유, 실제 확인 표면과 리비전, 남은 위험과 보류 단계를 보고한다.

## 필요한 단계만 연결하기

- 목표 재진술은 in-your-own-words, 요청문 다듬기는 sharpen, 용어 재정의는 reframe을 쓴다. 원리 설명은 teach, 직전 답변 풀이는 bro, 진행 요약은 ketchup을 쓴다.
- 검증은 기존 프로젝트 verify-*를 먼저 읽는다. 검증 절차 작성·보수가 범위에 있으면 create-verification-skill 또는 maintain-verification-skill을 쓴다. 정형 모델은 create-formal-verification-skill 또는 maintain-formal-verification-skill과 statechart를 사용한다.
- 문서 구조는 technical-writing, 군더더기 제거는 unslop을 쓴다. 교훈 제안은 reflect, 반복 오류 방지는 correct, 지침 제거 실험은 no-prose로 구분한다. 학습 과정에서 수정 권한을 확대하지 않는다.
