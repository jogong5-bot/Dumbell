# 두 앱 UX 개선 2차 (2026-12-04)
목표: 덤벨(index.html)·Fool(food/index.html)을 앱 의도에 맞게 더 쓰기 편하게 — 기록 형식·계산식은 그대로.

## 작업 나누기 (겹치는 파일 없음)
- A (Fool, food/index.html, 보통): review/ux/ux-final.md 중간 5~11 + 낮음 12~22 중 아직 안 고친 것. 스펙 review/ux2/spec-fool.md
- B (덤벨, index.html, 보통): 의도·인터뷰 기준 개선 4~6개 스스로 찾아 구현. 스펙 review/ux2/spec-dumbbell.md

## 체크리스트 (검수 기준)
1. 두 앱 모두 headless Edge로 열었을 때 콘솔 에러 0건
2. 작업자 보고서(review/ux2/report-*.md)에 적힌 항목마다 화면에서 실제로 확인한 증거(스크린샷 경로나 DOM 값)
3. data.json·food.json 필드 형식 그대로(새 필드 없음, 기존 필드 의미 그대로)
4. 덤벨 진도·추천 무게 계산(exRate, P, Pr, 백오프), Fool model()·wAM() 계산 결과 변경 없음
5. 이전 동작 회귀 없음: 덤벨 세트 저장·휴식·휴식 끝 알람, Fool 패드 9칸·★원통·몸무게 모드·날짜 넘기기

## 실행 검사
python -m http.server 8765 (프로젝트 폴더) → headless Edge
"C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" --headless=new --disable-gpu --virtual-time-budget=6000 --window-size=390,844 --screenshot=<png> http://localhost:8765/<경로>
콘솔 에러는 --enable-logging=stderr --v=0 출력에서 "Uncaught"/"ERROR:CONSOLE" 검색 또는 임시 페이지로 window.onerror 수집.
