# shipping · 검증된 연속 PR 병합

1. 저장소와 스택 순서, 각 base·head·patch-id를 확정한다. 최신 diff마다 작성에 관여하지 않은 검증자가 swarm workers 모델로 실제 표면을 검증한다.
2. 각 PR에 SHA·방법·근거와 PASS, PASS+NOTES 또는 FAIL을 기록한다. CI 성공, 봇 리뷰, arena 심사로 대신하지 않는다. 실패·누락은 차단한다.
3. 변경 후 patch-id 동일성을 확인한 경우에만 이전 판정을 재사용한다. 다르면 독립 재검증한다. CI와 저장소 요건은 항상 현재 head에서 다시 확인한다.
4. 유효한 병합 위임과 정책 허용을 확인한 뒤 PASS 또는 PASS+NOTES인 연속 구간만 아래부터 병합한다. 매번 다음 base와 head를 갱신한다. 첫 미충족에서 멈추고 나머지는 건드리지 않는다.
