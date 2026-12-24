# Orca Skills

Orca에서 실제 업무를 맡길 때 사용할 Agent Skill 단위를 만들고 검증하는 저장소입니다. 각 단위는 독립적으로 살펴보고 필요한 스킬만 선택해 연결할 수 있도록 정리합니다. 현재 내용은 검증 중인 초안이며, 완성된 공통 프레임워크나 배포 패키지를 뜻하지 않습니다.

## 스킬 단위

- [Blindspot](blindspot/README.md) · 빠진 결정과 기존 동작을 근거로 확인하고 한 번에 하나씩 논의
- [Setup](setup/README.md) · Orca Bot Home 및 상시 Chat 설정 지원
- [PM Workflow](pm-workflow/README.md) · 작업 계획, 실행, 검증 흐름을 선택하는 공용 스킬 초안

## 작성 기준

- [스킬 단위 템플릿](docs/skill-template.md)에서 기본 구조와 junction 사용 시 파일 배치 원칙을 확인합니다.
- 각 단위의 `README.md`에서 목적, 상태, 설계 결정을 확인하고, 실행에 필요한 파일은 해당 스킬 디렉터리 안에 둡니다.
- 실제 사용에서 확인한 문제와 검증 결과를 반영하며, 검증되지 않은 예시는 완성된 동작으로 표현하지 않습니다.
