# autopilot-full · 제작부터 위임된 병합까지

1. PR마다 한 owner에게 구현부터 유지보수까지 맡기고 PM은 판정을 관리한다.
2. opening-a-pr 후 각 owner가 CI·리뷰를 처리한다. 작성에 참여하지 않은 별도 swarm이 전체 스택을 검증한다.
3. shipping의 개별 판정과 변경 재검증을 적용한다. 큰 변경은 전체 swarm을 다시 돌린다.
4. shipping의 위임·저장소 요건과 연속 구간 규칙으로만 병합하고 잔여 차단점을 보고한다.
