---
name: git-flow
description: develop 기반 feature를 git worktree로 진행하고, GitHub Issue→구현→PR과 상태 라벨(pending/WIP/implemented/released)을 맞춘다. 신규 기능 착수, worktree로 진행, git-flow, 이슈 먼저 만들기가 요청되면 사용한다.
---

# Git Flow (Issue → worktree → PR)

## 상태

`ver0` draft. 실제 서비스 저장소 관찰 전. Loop agent 자동 수거·Actions 자동 라벨은 범위 밖.

## 목적

Agent가 기능을 맡았을 때 다음을 빠뜨리지 않는다.

1. GitHub Issue로 작업을 등록·상태 표시
2. `develop`에서 feature branch + worktree
3. 구현 후 `develop` 대상 PR
4. merge 결과에 맞는 이슈 라벨

## 사용 시점

- 신규 기능·개선을 git-flow로 진행할 때
- “이슈 만들고 worktree로 해줘” / “develop 기준으로 파줘”
- 기존 `pending` Issue를 집어 구현할 때
- develop/main merge 후 이슈 상태를 맞춰 달라는 요청

## 입력

- 할 일 한 줄 요약 (제목)과 배경·완료 조건(있으면)
- 대상 GitHub 저장소 (`owner/name` 또는 현재 remotes)
- (선택) 이미 있는 Issue 번호
- (선택) worktree 경로 관례

## 도구

- `git` (fetch, branch, worktree, commit, push)
- GitHub CLI `gh` 또는 동등 API (Issue/PR/label)
- 저장소에 [`pull-request`](../../../../.cursor/skills/pull-request/SKILL.md) Skill이 있으면 PR 제목·본문·생성은 그 절차를 따른다

## 절차

### A. 신규 작업 착수

#### 1. 요청 한 줄로 고정

- 제목, 왜 필요한지, 완료로 볼 신호
- 불명확하면 구현을 막지 않는 범위에서만 짧게 확인한 뒤 가정을 이슈 본문에 적는다

#### 2. Issue 생성 (또는 재사용)

아직 Issue가 없으면 GitHub Issue를 만든다.

- title: 요청 요약
- body: 배경, 완료 조건, 가정
- label: `pending` 부여

이미 Issue가 있으면 번호를 확인하고 본문이 목적과 맞는지 읽는다.

**완료 게이트:** Issue URL/번호 없이 다음 단계로 가지 않는다.

#### 3. feature branch + worktree

```bash
git fetch origin develop
git worktree add -b feature/<issue-number>-<short-slug> \
  ../<repo>-feature-<issue-number>-<short-slug> \
  origin/develop
```

프로젝트에 worktree 경로 관례가 있으면 그걸 쓴다. 기본 트리를 다른 브랜치로 체크아웃해 작업을 섞지 않는다.

#### 4. 착수 상태

Issue 라벨을 `pending` → `work-in-progress`로 바꾼다 (진행 라벨은 하나만).

이 worktree에서만 구현·커밋한다.

### B. 구현 종료 → PR

#### 5. 구현 완료 점검

- 요청한 완료 조건 충족 여부
- worktree가 깨끗한지(또는 남은 변경을 커밋할지)
- Issue 본문의 가정과 어긋난 결정이 있으면 PR/이슈에 남김

#### 6. push + PR

```bash
git push -u origin feature/<issue-number>-<short-slug>
```

PR:

- **base:** `develop`
- **head:** feature 브랜치
- 본문에 Issue 연결 (`Closes #N` / `Fixes #N` — 저장소 관례)
- `pull-request` Skill이 있으면 제목·본문·템플릿은 그쪽 절차

**완료 게이트:** PR URL이 생긴 뒤에야 “구현 제출 완료”로 보고한다. 이 시점 라벨은 보통 여전히 `work-in-progress`다 (`implemented`는 develop merge 후).

### C. 상태 동기화 (merge 관찰 시)

#### 7. `develop` merge → `implemented`

PR이 `develop`에 merge된 것을 확인하면:

- Issue 라벨: `work-in-progress` 제거, `implemented` 부여
- (선택) worktree 제거: `git worktree remove <path>` 및 원격 feature 브랜치 삭제 정책은 저장소 관례

Automation이 라벨을 달면 Agent는 중복으로 덮지 않고 일치 여부만 확인한다.

#### 8. `main` 반영 → `released`

해당 변경이 `main`에 들어간 것을 확인하면:

- `implemented` 제거, `released` 부여

`develop` → `main` 승격 PR/릴리스 절차의 세부 정책(승인, 태그, 배포)은 이 Skill이 강제하지 않는다. 요청받았거나 저장소에 명시된 경우에만 수행한다.

### D. 기존 pending Issue만 집어 구현

1. Issue 읽기 → `work-in-progress`로 전환
2. 절차 3부터 동일

## 출력 형식

착수·제출·상태 동기화 후 짧게 남긴다.

```md
## git-flow

- Issue: #N (URL) — label: …
- Branch: feature/…
- Worktree: …
- PR: (없으면 “미제출”) base=develop
- Next: 구현 | 리뷰 대기 | implemented 확인 | released 확인
```

## 완료 조건

- Issue가 있고 착수 시 `work-in-progress`다
- 작업이 `develop`에서 분기한 worktree에서 이루어졌다
- 제출 시 `develop` 대상 PR이 있다
- develop/main merge를 다룬 경우 라벨이 Rule 표와 일치한다

## 실패 조건

- Issue 없이 커밋/PR
- PR base가 `main`인 feature PR
- 라벨이 채팅 주장과 다르거나 진행 라벨이 둘 이상
- 기본 트리에서 여러 feature를 섞어 커밋

## Script / Automation 후보

- Script: worktree add/remove, 브랜치 이름 정규화
- Automation: `pull_request` closed+merged to `develop`/`main` 시 라벨 전환

코드화 이점이 확인되기 전에는 Agent+`gh` 수동 갱신으로 둔다.
