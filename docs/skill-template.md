# 스킬 기본 구조

스킬 단위(`<unit>`) 하나를 만들 때의 기본 구조입니다. 필요하면 폴더나 파일을 더할 수 있습니다. 예를 들어 `CHANGELOG.md`나 `plugin.json` 같은 버전 관리 파일, `playbooks/` 같은 스킬 고유 폴더가 있습니다. 빈 폴더는 만들지 않습니다.

```text
<unit>/
├── README.md              # 필수
├── docs/                  # 선택: 사용법·설계 문서
└── skills/                # 필수
    └── <skill-name>/
        ├── SKILL.md       # 필수
        ├── references/    # 선택: 실행 중에 읽는 문서
        └── scripts/       # 선택: 실행 스크립트
```

`README.md`에는 다음을 적습니다.

- 목적
- 상태: `draft` 또는 `사용 중`
- 설계 결정

## 실행 중에 읽는 파일의 위치

**스킬이 실행 중에 읽는 파일은 모두 `<skill-name>/` 안에 둡니다.** Windows 정션(junction)으로 설치하면 이 폴더만 연결되므로, `<unit>/docs/`처럼 바깥에 있는 파일은 읽을 수 없습니다.

## SKILL.md 시작 양식

`name`은 폴더 이름(`<skill-name>`)과 같게 씁니다. `description`에는 하는 일과 사용할 상황을 적습니다.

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
