# Git Flow (Issue → worktree → PR) — ver0 Example

바이브코딩·다중 작업에서 진척이 흩어지지 않도록, **GitHub Issue를 진행판**으로 두고 `develop` 기반 feature **worktree**와 **Issue → 구현 → PR** 순서를 Agent가 지키게 하는 draft 예시입니다.

출처 메모와 유튜브 숏 맥락은 [`workshop/git-flow-collaboration.md`](../../workshop/git-flow-collaboration.md)에 정리했습니다. **검증 대상**이지 완성된 표준이 아닙니다.

## 해결하려는 문제

- 작업이 채팅·로컬 브랜치에만 남아 “뭐가 끝났는지” 보기 어렵다
- Issue 없이 구현하거나, PR base·브랜치 전략이 요청마다 달라진다
- `develop` 반영과 `main` 반영을 같은 “완료”로 취급하기 쉽다

## 상태

`draft` — Rule·Skill 초안만 있음. 실제 서비스 저장소에서 worktree·라벨·merge 관찰은 아직 하지 않음.

## 구성

```text
Rule   → base 브랜치, Issue 선행, 상태 의미, 금지 패턴
Skill  → 착수·구현·PR·상태 갱신 절차
Automation (후보) → merge 시 라벨 자동 전환
Script (후보) → worktree 생성·정리
```

- [`rules/git-flow.mdc`](rules/git-flow.mdc)
- [`skills/git-flow/SKILL.md`](skills/git-flow/SKILL.md)
- [`automation.md`](automation.md) — 아직 구현 없음, 후보만

## ver0 가정

| 항목 | 가정 |
|---|---|
| 이슈 상태 | GitHub Labels: `pending`, `work-in-progress`, `implemented`, `released` |
| feature base | 항상 `develop` |
| 브랜치 이름 | `feature/<issue-number>-<short-slug>` |
| worktree 경로 | `../<repo>-<branch-slug>` (프로젝트 관례가 있으면 그걸 우선) |
| PR 작성 | 저장소에 `pull-request` Skill이 있으면 그쪽에 위임 |
| Loop agent 자동 수거 | 범위 밖 |

## ver0에서 일부러 하지 않은 것

- GitHub Actions / Projects 보드 실물
- worktree 헬퍼 스크립트
- 핫픽스·릴리스 열차 정책 확정
- `.cursor/` 승격
- 이슈 라벨로 idle agent를 깨우는 Loop 오케스트레이션

## 검증 방법 (다음 실험)

소비 저장소에서 Skill 절차대로 한 사이클만 돈다.

완료로 보는 신호:

- Issue URL + `work-in-progress` 라벨 후 worktree에서 커밋
- `develop` 대상 PR에 `Closes`/`Fixes`로 이슈 연결
- develop merge 후 `implemented`, main 반영 후 `released` (수동 또는 후보 Automation)

실패로 보는 신호:

- Issue 없이 feature 브랜치만 생김
- PR base가 `main`
- 상태가 채팅에만 있고 라벨이 안 맞음

## 관찰 템플릿

```md
## 관찰 (git-flow-ver0)

1. 바로 도움이 된 내용
2. 불필요하거나 과도했던 내용
3. 다음 실행에서 바꿀 한 가지
```
