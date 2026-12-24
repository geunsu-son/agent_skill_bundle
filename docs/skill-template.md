# 스킬 단위 템플릿

스킬 단위(`<unit>`)는 `README.md`와 `skills/`를 기본으로 합니다. 단위 수준의 `docs/`는 선택 사항입니다. 각 스킬에는 `SKILL.md`가 필요하며, 실행 중 참조하는 문서와 스크립트가 있을 때만 `references/`와 `scripts/`를 추가합니다. 필요한 파일이나 폴더는 이 구조 외에도 더할 수 있습니다. 빈 폴더는 만들지 않습니다.

```text
<unit>/
├── README.md                 # 필수
├── docs/                     # 선택: 단위 수준 문서
└── skills/                   # 필수
    └── <skill-name>/
        ├── SKILL.md          # 필수
        ├── references/       # 선택: 실행 중 참조할 자료
        └── scripts/          # 선택: 실행 스크립트
```

`README.md`에는 단위의 목적, 현재 상태, 주요 설계 결정을 적습니다. 변경 이력 파일이나 플러그인 매니페스트를 기본 산출물로 만들지 않습니다.

## 실행 중에 읽는 파일의 위치

Windows junction으로 설치할 때는 `<unit>/skills/<skill-name>/` 하나를 대상 프로젝트의 `.cursor/skills/<skill-name>/`에 연결합니다. 따라서 스킬이 실행 중에 읽는 자료와 실행에 필요한 스크립트는 해당 `<skill-name>/` 안에 둡니다. 단위 수준의 `docs/`는 설치된 스킬에서 직접 읽을 수 없습니다.

## SKILL.md 시작 양식

`name`은 폴더 이름(`<skill-name>`)과 같게 씁니다. `description`에는 스킬의 역할과 사용할 상황을 적습니다.

```markdown
---
name: <skill-name>
description: <무엇을 하는지>. <어떤 요청이나 상황에서 사용하는지>.
---

# <스킬 제목>

## 절차

1. <단계>

## 완료 조건

- <확인할 수 있는 결과>
```
