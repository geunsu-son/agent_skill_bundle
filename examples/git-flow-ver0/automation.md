# Automation 후보 (미구현)

ver0에서는 Agent가 merge를 확인한 뒤 `gh`로 라벨을 맞춘다. 같은 전환이 반복되면 GitHub Actions 등으로 옮긴다.

## 제안 트리거

| 이벤트 | 이슈 라벨 |
|---|---|
| PR merged into `develop` | → `implemented` (`work-in-progress`/`pending` 제거) |
| 동일 변경이 `main`에 merge (릴리스 PR 등) | → `released` (`implemented` 제거) |

## 전제

- Issue 연결: PR body의 `Fixes`/`Closes` 또는 동일 브랜치 명규칙
- 라벨 이름: `pending`, `work-in-progress`, `implemented`, `released`
- feature PR base는 `develop`

## 아직 정하지 않은 것

- `main` 직행 핫픽스 PR을 `released`로만 둘지, `implemented`를 건너뛸지
- squash merge 시 커밋 메시지와 이슈 연결 방식
- Projects 보드와 라벨 동시 사용 여부

실물 workflow YAML은 소비 저장소에서 첫 관찰 이후에만 추가한다.
