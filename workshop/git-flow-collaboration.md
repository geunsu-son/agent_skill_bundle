# 작업 아이디어 정의

## 작업 이름

GitHub 이슈 중심 develop/feature git-flow (worktree + Issue → 구현 → PR)

## 출처

- 사용자 메모(이미지): develop base feature branch + worktree, 구현 전 Issue / 구현 후 PR, 이슈 상태 `pending` → `work in progress` → `implemented` → `released`
- [유튜브 숏](https://www.youtube.com/shorts/sLN0eW_3THY) (바이브마피아): 바이브코딩 시 작업이 뒤섞여 진척을 놓치기 쉬우니, GitHub Issue 목록만 보면 구현 상태가 보이게 하고, (확장) Loop agent가 Issue를 집어 구현·PR까지 맡긴다

## 해결하려는 문제

여러 작업을 동시에 맡기면 “뭐가 끝났고 뭐가 진행 중인지”가 채팅·로컬 브랜치에 흩어진다. GitHub를 단일 진행판으로 쓰지 않으면 Agent/사람이 상태를 추적하기 어렵다.

## Agent가 수행할 작업

1. 신규 기능은 `develop`을 base로 feature branch를 만들고 **git worktree**에서 작업한다
2. 구현 **전에** GitHub Issue를 만들고 상태를 `pending` → 착수 시 `work in progress`로 둔다
3. 구현을 마치면 GitHub PR을 연다 (base: `develop`)
4. PR이 `develop`에 merge되면 이슈를 `implemented`로, `main`에 반영되면 `released`로 맞춘다

## 기대 결과물

- Agent가 위 순서를 빠뜨리지 않게 하는 **Rule + Skill** (ver0 draft)
- (후보) merge 시 라벨을 바꾸는 **Automation** / worktree 생성·정리 **Script**
- GitHub Issue·PR 링크와 현재 상태 라벨이 남아, 웹만으로 진척을 읽을 수 있음

## 현재 방식과 불편한 점

채팅에 여러 요청을 쌓아 두면 완료/미완료가 섞인다. 브랜치·worktree·이슈·PR 순서가 요청마다 달라지면 “개발자처럼” 진척판을 유지하기 어렵다.

## 실행 시점 또는 조건

- 신규 기능·개선을 이 저장소(또는 소비 프로젝트)에서 시작할 때
- “이슈 만들고 진행해”, “git-flow로”, “worktree로 파줘” 등 협업 흐름을 요청할 때
- 이미 열린 Issue를 집어 구현할 때 (상태만 WIP로 올리고 동일 절차)

## 판단 기준과 제약

- Issue 없는 구현 시작 금지
- feature의 PR base는 `develop` (직접 `main` PR 금지 — ver0 가정)
- 상태 의미는 고정: `pending` / `work in progress` / `implemented` / `released(main 반영)`
- 이 저장소의 기존 `pull-request` Skill과 역할이 겹치면 PR 본문·생성 절차는 그쪽에 맡긴다

## 완료 조건

- 새 작업마다 Issue URL이 있고, 착수 전/후 라벨이 규칙과 맞다
- 작업 디렉터리가 `develop`에서 분기한 worktree다
- 구현 종료 시 `develop` 대상 PR이 있다
- merge 후 상태(`implemented` / `released`) 갱신 책임이 Skill 또는 Automation에 명시되어 있다

## 가정 (ver0)

1. **이슈 상태는 GitHub Labels**로 표현한다 (`pending`, `work-in-progress`, `implemented`, `released`). Projects 보드 컬럼은 쓰지 않는다.
2. 브랜치 이름: `feature/<issue-number>-<short-slug>`
3. worktree 경로: 저장소 형제 디렉터리 `../<repo-name>-<branch-slug>` (소비 프로젝트가 다른 관례면 그 관례를 따른다)
4. `implemented` / `released` 전환의 **정본**은 merge 이벤트다. ver0 Skill은 Agent가 merge를 확인했을 때 라벨을 맞추고, 자동 라벨러는 Automation 후보로만 적는다.
5. `develop` → `main` 승격(릴리스 PR) 절차는 **별도 thin 절차**로만 스케치하고, 상세 릴리스 정책은 소비 프로젝트에 맡긴다.
6. 유튜브의 Loop agent(라벨로 idle agent 기동·쉬운 이슈 자동 merge)는 **이 ver0 범위 밖**. 사람/Agent가 이슈를 고르는 수동 흐름만 다룬다.
7. `.cursor/` 승격은 하지 않는다. 예시는 `examples/git-flow-ver0/`.

## 논의·모호한 점 (사용자 확인 권장)

구현에 영향이 큰 순:

1. **상태 저장소**: Labels vs GitHub Projects vs 둘 다?
2. **`released` 트리거**: `main`에 해당 커밋/PR이 들어온 순간인가, 태그·배포 완료 후인가?
3. **상태 갱신 주체**: Agent가 `gh`로 라벨을 바꿀까, Actions가 merge 시 자동으로 바꿀까?
4. **핫픽스**: `main`에서 바로 고쳐야 할 때도 develop/worktree 규칙을 강제할까?
5. **이 공방 저장소 vs 소비 서비스**: 이 Skill을 바로 이 monorepo에 쓸지, 특정 서비스 repo에만 설치할지?

## 상태

`draft` — 최소 Rule·Skill 예시까지. 실제 서비스 repo에서 worktree·라벨·merge 관찰은 아직 없음.

## 작은 실험 (다음)

소비 프로젝트 하나에서:

1. 빈 Issue 생성 → WIP 라벨 → worktree → 최소 커밋 → develop PR
2. develop merge 후 `implemented` 라벨이 남는지
3. (선택) develop→main 후 `released`까지

관찰 항목:

1. 바로 도움이 된 내용
2. 불필요하거나 과도했던 내용
3. 다음 실행에서 바꿀 한 가지
