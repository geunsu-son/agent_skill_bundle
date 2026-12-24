---
name: setup-chat
description: 직접 호출해 현재 상시 비-Home Orca Chat의 전용 지침 Markdown을 만들거나 갱신하고 `SOUL.md`의 해당 Chat 대응을 연결한다. 상시 Chat 설정이 필요할 때 사용한다.
disable-model-invocation: true
---

# Setup Chat

## 범위
- 사용자의 직접 호출은 현재 Chat이 상시 비-Home Chat이라는 뜻으로 간주한다. Home Chat이면 중단한다. 제목으로 설정 절차를 분기하지 않는다.
- 임시 TF의 설정은 범위 밖이다. 현재 Chat이 임시 TF임을 알 수 있으면 중단한다.
- 이 Skill이 현재 Bot의 `skills/setup-chat`에 이미 연결되어 있어야 한다. Skill 연결·초기 설치는 이 절차의 범위가 아니다. 연결이 없다면 직접 만들거나 연결하지 말고 중단한다.
- 현재 Chat의 전용 지침 Markdown과 `SOUL.md`의 해당 Chat 대응만 다룬다. 다른 Chat, Bot Home 지침, 공통 지침, 모델 설정은 변경하지 않는다.

## 절차

1. 현재 Chat이 Home이 아닌지 확인한다. 직접 호출을 상시 Chat 지정으로 보고, 제목이나 `[TF]` 같은 이름으로 다른 절차를 선택하지 않는다.
2. 현재 Chat의 기존 지침과 `SOUL.md`의 해당 Chat 대응을 읽는다. 기존 instruction Markdown 경로와 SOUL 참조 형식을 확인한다. 파일이 없으면 기존 저장 규칙을 따라 새 전용 Markdown을 제안한다. 경로나 참조 형식을 확인할 수 없으면 추측하지 말고 확인을 요청한다.
3. 기존 업무·권한·응답 기준을 보존하고, 빠진 정보와 사용자가 변경을 요청한 값만 확인한다. Chat 권한은 `SOUL.md`에 정한 Bot 권한을 넘지 않게 한다. 필요한 권한이 더 넓다면 적용하지 말고 범위 초과를 알린다.
4. 현재 Chat의 instruction Markdown과 SOUL의 Chat 대응에 필요한 차이만 함께 보여 준다. 새 파일은 전체 내용을 제시하고, 현재와 같은 값은 차이에서 제외한다.
5. 사용자가 승인한 뒤에만 두 파일을 적용한다. 일부만 바뀌면 남은 차이를 다시 보여 주고 재승인받는다.
6. 승인된 변경만 반영하고 현재 Chat의 업무·권한·지침과 SOUL 연결을 확인한다.

## 완료 조건

- 현재 상시 비-Home Chat의 instruction Markdown과 SOUL Chat 대응만 다뤘다.
- 기존 설정을 보존하고 확인 가능한 경로·참조 형식으로 승인된 변경만 적용했다.
- 승인 전 쓰기, Bot 권한 초과, 다른 Chat·Home·공통·모델 설정 변경이 없다.
