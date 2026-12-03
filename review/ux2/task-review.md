# 검수 — 두 앱 UX 개선 2차
프로젝트 C:/Users/Administrator/orca/projects/fool. 앱 파일 수정 금지(검수만). git commit·push 금지.
대상: 커밋 안 된 변경 `git diff -- index.html food/index.html` (덤벨 index.html, Fool food/index.html).
작업자 보고서: review/ux2/report-dumbbell.md, review/ux2/report-food.md. 계획·체크리스트: review/ux2/plan.md. 앱 의도: 프로젝트 CLAUDE.md.

## 할 일
1. diff를 읽고 각 보고 항목이 실제로 구현됐는지, 버그(기록 손실·잘못 저장·화면 깨짐·이벤트 먹통)가 없는지 확인.
2. 직접 실행: `python -m http.server 8765` → headless Edge("C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" --headless=new --virtual-time-budget=6000 --screenshot=...)로 두 앱을 열어 콘솔 에러 수집(필요하면 review/ux2/tmp/ 에 window.onerror를 모으는 임시 페이지, 끝나면 지움). 스크린샷은 review/ux2/shots/rv-*.png.
3. plan.md 체크리스트 5개 항목을 하나씩 판정(1 콘솔 에러 0, 2 보고 항목마다 증거, 3 JSON 형식 그대로, 4 계산 결과 변경 없음 — diff에서 exRate·model0·wAM·trendSeries 등 계산 코드가 안 바뀌었는지, 5 회귀 없음).
4. 결과를 review/ux2/review.json 에 표준 JSON으로:
{"score": 0-10 정수, "checklist": [{"item": "...", "pass": true, "evidence": "실제 확인한 결과"}], "run_errors": 0 이상 정수, "fixes": ["작업자에게 줄 구체적 수정 지시(파일·위치·고칠 내용)"]}
중복 키·NaN·주석 금지. 8점 이상 + 전부 pass + run_errors 0 이면 합격.
5. worker_done 보고: 점수 한 줄 + review.json 경로.
