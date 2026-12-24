---
name: arena
description: /arena 명시 호출 또는 PM 내부 단계에서 경쟁 구현 비교 또는 Bakeoff.
disable-model-invocation: true
---

# arena

먼저 [공통 계약](../pm-workflow/worker.md)을 적용한다.

직접 호출·Bakeoff, feature 복수안, 큰 설계·논쟁, 비가역적 설계 선택, 넓은 영향 조사, eval 후보 생성에 적용한다.

1. Frame — owner가 동일 입력, 제약, 성공 기준과 비공개 채점표를 고정한다.
2. Fan out — arena runners에 같은 과제를 주고 채점표·타 후보는 숨긴다. 별도 worktree나 출력 위치를 쓴다. 하위 배정이 금지된 담당자는 직접 diff를 소유하고 부모에게 분리 심사를 맡긴다.
3. Cross-judge — 각 후보마다 arena cross-judge pool에서 해당 변경을 작성하지 않은 리뷰어 정확히 1개를 고른다. 다른 제공자가 설정·사용 가능하면 우선하며, 부모 제공자만으로 독립성을 판정하지 않는다. 익명 후보와 채점표로 근거를 받는다. 적격 리뷰어가 없으면 그 후보는 독립 심사되지 않은 것으로 남기고 작성자를 리뷰어로 대체하지 않는다.
4. Pick — owner가 모든 후보를 끝까지 읽고 실제 제약과 심사 근거로 base를 선택한다.
5. Graft — 다른 안의 독립적인 장점 보통 한두 개를 결합하고 출처와 이유를 남긴다.
6. Verify — 실제 표면에서 합친 결과를 확인한다. 실패하면 결합부를 고치고 후보 전제가 갈리면 다시 Frame한다. 심사 결과는 shipping 판정에 쓰지 않는다.
