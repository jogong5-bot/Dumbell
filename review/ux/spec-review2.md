# 재검수 (1회째 재작업 후)
작업자들이 지난 검수의 fixes(심각도 조정·겹침 표시)를 반영했음. 기존 review/ux/ux-final.md·review.json을 참고하되, 세 보고서를 다시 확인해 체크리스트 1~4를 새로 판정하고 ux-final.md와 review.json을 덮어쓸 것. 이미 맞음으로 확인된 문제 내용은 다시 재현할 필요 없음(심각도와 겹침 위주로 확인).

# 과제: UX 점검 검수 + 하나로 합치기
대상 보고서: `review/ux/ux-1.md`(입력 흐름), `review/ux/ux-2.md`(정보 보여주기), `review/ux/ux-3.md`(처음 사용·예외·접근성). 계획: `review/ux/plan.md`. 작업자 규칙: `review/ux/common.md`.
앱: `food/index.html` (설명은 루트 `CLAUDE.md`의 "# Fool"). **앱 코드 수정 금지.**

## 할 일
1. 보고서의 문제 30개를 하나씩 **직접 확인**: 적힌 줄 번호의 코드를 읽고, 필요하면 common.md의 Edge 헤드리스 방법(PowerShell 경유, 사본에 시험 코드 끼우기)으로 재현. 판정: 맞음 / 부분적으로 맞음 / 틀림(이유).
2. 심각도가 기준에 맞는지 확인(높음 = 기록이 틀리거나 잃거나 막힘·자주 헷갈림).
3. 체크리스트 4번 확인: `git diff --quiet food/index.html` 종료코드 0.
4. `review/ux/ux-final.md` 작성 — 맞음·부분적으로 맞음만, 중복 합치고 심각도 → 고치기 쉬움 순으로 정렬. 형식(한국어, 쉬운 말):
   ```
   # Fool UX 점검 결과 (합본)
   요약 3줄
   ## 높음
   1. <문제 한 줄> — 위치 food/index.html:줄 · 왜 불편 한 줄 · 고칠 방법 한 줄 · 고치기: 쉬움|보통|어려움 · 출처 ux-N #k
   ## 중간 ...
   ## 낮음 ...
   ## 틀려서 뺀 것
   - ux-N #k: 이유 한 줄
   ```
5. `review/ux/review.json` 작성 (표준 JSON, 중복 키·주석 금지):
   {"score": 0~10 정수, "checklist": [{"item": "...", "pass": true/false, "evidence": "실제 확인한 결과"}], "run_errors": 0 이상 정수, "fixes": ["작업자에게 줄 구체적 수정 지시", ...]}
   checklist는 plan.md의 체크리스트 1~4번 그대로. score는 보고서들의 정확도·증거 품질 기준(틀린 문제가 30개 중 5개 넘으면 7점 이하).
6. 끝나면 worker_done: ux-final.md 경로 + 확인 결과(맞음/부분/틀림 개수) + score 한 줄.
