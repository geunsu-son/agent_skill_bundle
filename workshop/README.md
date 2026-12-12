# Workshop

아직 정리되지 않은 아이디어와 다음 실험 재료를 잠시 올려두는 작업대입니다.

완성된 문서는 `docs/`, 실제 형태를 갖춘 예시는 `examples/`로 이동합니다. 여기의 메모는 결론이 아니라 질문이어도 됩니다.

## 메모 형식

```md
## 아이디어 이름

### 문제
무엇이 반복해서 불편한가?

### 가설
Rule, Skill, Script, Automation 중 무엇으로 해결할 수 있을까?

### 작은 실험
가장 적은 구현으로 무엇을 확인할까?

### 관찰
실제 사용했을 때 무엇이 달랐나?

### 다음 작업
유지, 수정, 분리, 폐기 중 무엇을 할까?
```

## 현재 작업대

### 도메인 스토리텔링 워크숍 담당자 — ver0 testing

- 정의: [`domain-storytelling-workshop.md`](domain-storytelling-workshop.md)
- 예시: [`examples/domain-storytelling-workshop-ver0/`](../examples/domain-storytelling-workshop-ver0/README.md)
- Rule: 워크숍 담당자, 한 질문씩 진행, 사실·가정 분리, 확인 전 구현 금지, 경계는 draft, 현재 업무 중심·설계 모드 중단 gate
- Skill: 새 작업/이어하기 → 모드(탐색 인터뷰 / 구현 전 정리) → 경계 draft → 스토리 → 확인 → Markdown 저장. 니즈 vs 구현 결정 분리, 설계 지속 시 중단. 연결점은 확인 후·선택
- Script·Automation·`.cursor/` 승격은 하지 않음
- catalog `testing` 등록. [Issue #21](https://github.com/geunsu-son/agent_skill_bundle/issues/21) 탐색 모드·경계 draft, [Issue #24](https://github.com/geunsu-son/agent_skill_bundle/issues/24) 목적·니즈·설계 중단·**워크숍 담당자만** 반영. 다음 실험: 역할 gate 없는 인터뷰가 구현 유도 체감을 줄이는지

### 세션 경제 브리핑

- 방향을 단정하지 않되 결론을 회피하지 않는 기준이 필요함
- 상승·하락·횡보 중 가장 유력한 시나리오와 유력도를 제시
- 주 시나리오의 무효화 조건을 함께 제공
- 뉴스 목록보다 직장인이 바로 확인할 변수와 다음 판단 시점을 우선
- 경제 캘린더와 시장 데이터 수집을 Script로 분리할 수 있는지 검토
- 실제 브리핑 결과를 저장하고 판단 일관성을 비교하는 방법 필요

### 웹 크롤러 제작 Rule·Skill — ver0 완료

- ver0 예시: [`examples/web-crawler-ver0/`](../../examples/web-crawler-ver0/README.md) (Rule, Skill, SPA·API 참고 문서)
- 3패턴 testing으로 절차 검증 완료 — 사이트별 스크립트·testing 기록은 예시에 보관하지 않음
- 다음: 실제 크롤 요청에서 Skill만으로 수행되는지 관찰, 반복 시 Script·`.cursor/` 승격 검토

### 커리어 매니지먼트 — ver0 이 저장소 작업 마감

- ver0 예시: [`examples/career-management-ver0/`](../../examples/career-management-ver0/README.md)
- Rule: 커리어 매니저 역할·트렌드·이력 해석·조언 윤리·웹 포트폴리오
- Skill: 상담 3종, 웹 포트폴리오 3종, 지원·성장 6종
- 스택: Next.js+Vercel, HTML+Cloudflare
- 이 저장소에서는 draft 예시로 마감. `.cursor/` 승격·Script·Automation은 하지 않음
- 다음 실험: 다른 저장소에 번들을 세팅해 실제 상담·배포 품질을 관찰하고 결과를 이 공방에 되돌림

### 도메인 기반 데이터 분석 — 이 저장소 작업 마감

- 예시: [`examples/domain-data-analysis/`](../examples/domain-data-analysis/README.md) (Rule, Skill)
- 캐글 선정 4건으로 절차 검증 완료 — 케이스별 testing 기록은 예시에 보관하지 않음
- 해석·보고서는 임원진/대중 gate 후 작성
- 다음: 이벤트 로그 퍼널, 대조 실행, `.cursor/` 승격

### 블로그 스타일 학습·원고 작성 — ver0 draft

- 정의: [`blog-style-writing.md`](blog-style-writing.md)
- 예시: [`examples/blog-style-writing-ver0/`](../examples/blog-style-writing-ver0/README.md)
- Rule: 문체 근거, 내용 날조 금지, 미게시
- Skill: 수집(Web Crawler Craft 의존), 스타일 팩, 초고·첨삭, 오케스트레이션
- 이 저장소 검증: fixture 3편으로 스타일 팩 1회 추출 (`fixtures/sample-style-pack/`)
- 실제 URL 수집·원고는 소비 저장소 `blog_agnet`에서 진행. 공방에는 관찰만 되돌림
- 2026-08-27: [Issue #11](https://github.com/geunsu-son/agent_skill_bundle/issues/11) 사용 기록 수신. Blog Style Writing 본문은 수정하지 않음. `report-bundle-feedback`만 기록형으로 수정
- `.cursor/` 승격·게시 API·미세조정은 하지 않음

### MCP 서버 제작 — ver0 이 저장소 작업 마감

- 예시: [`examples/mcp-server-craft-ver0/`](../examples/mcp-server-craft-ver0/README.md)
- 정의: [`mcp-server-craft.md`](mcp-server-craft.md)
- 상태: `testing`. 이 저장소 구현은 여기서 종료
- Rule: 작업 표면, 공유 서버 여부, 두 겹 신원, 전송·품질
- Skill: 범위, 호출자·워크로드 인증, 도구 구현, 연결·검증 + 오케스트레이션
- 참고: `purple-context-mcp` README (GWS=신원, 데이터=공유 검색, IRSA, `retrieve` 하나)
- `.cursor/` 승격·서버 복제·Script는 하지 않음
- 다음 실험: 실제 MCP 제작 요청에서 절차를 검증하고 관찰을 이 공방에 되돌림

### 프로그램 검증 vs LLM reviewer — testing 1건

- 정의: [`programmatic-verification-vs-llm-reviewer.md`](programmatic-verification-vs-llm-reviewer.md)
- 데이터: 캐글 Telco Customer Churn 공개본(7,043행). 테스트 코드는 삭제, 관찰만 남김
- 수치 슬라이스: 스크립트 23ms로 심은 오류 E1–E3 전부 검출. reviewer도 잡았으나 역산 1개 프로토콜이면 E3를 건너뛸 수 있음
- 끝-끝 시간: Path A ≈147초, Path B ≈125초. 판단 LLM이 지배. reviewer를 켠 채로는 체감 단축이 작음
- 판단(E4 인과): 프로그램으로 못 잡음. 양쪽 reviewer가 실패 처리
- 번들 SSOT는 아직 바꾸지 않음

### GitHub Issue 중심 develop/feature git-flow — ver0 draft

- 정의: [`git-flow-collaboration.md`](git-flow-collaboration.md)
- 예시: [`examples/git-flow-ver0/`](../examples/git-flow-ver0/README.md)
- Rule: `develop` base, Issue 선행, worktree, 상태 라벨 의미, 금지 패턴
- Skill: Issue → worktree → 구현 → `develop` PR → merge 시 `implemented`/`released`
- Automation·Script는 후보만 (`automation.md`). Loop agent 자동 수거는 범위 밖
- `.cursor/` 승격 안 함. 다음 실험: 소비 저장소에서 1사이클 관찰

### 다음 후보

- `blog_agnet`에서 본인 URL로 수집→팩→초고→첨삭을 돌리고 관찰을 이 공방에 되돌림
- 데이터 검증 Skill
- 주간 리포트 Skill
- 분석 결과 검토 Rule
- 배포 전 검증 Skill
