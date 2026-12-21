# ✅ 완료 — 12/21 몸관리 코치(디코 닥달): buy-reminder/scripts/food_nudge.py 하루 09:00 목표·11:30 몸무게 재촉·15:00 점심 단백질·20:00 점검·00:00 마감 점수(⚖️🥩🏋️ 3개, 연속 기록)·일 22:00 주간 정리. 빈 것만 보냄. 단백질 130g·kcal 1900·주 5일은 파일 맨 위 상수.
- 다음: 1주 써 보고(12/27 주간 정리) 너무 시끄럽거나 순하면 시간·문구 조정. 끄기: buy-reminder 폴더에서 `python -I -X utf8 scripts/food_nudge.py uninstall`.

# ✅ 완료 — 덤벨 근비대 버전(v2) 배포 a38b27d (v1 보관 2f3d2bb). 12/20 사용자 "v2 기록 fresh하게" → 새 저장 키·data2.json, 시작 무게 v1 마지막의 90%(스모22·RDL24·로우16·사이드9·리버스컬14·리어플라이11·컬9·로우투하이4·리스트5·크런치3). 맨몸 운동도 4세트가 됨(setsOf), 접은 폰 5세트 칸은 실제로 안 봄 — 사용자가 써 보고 말하면 손봄
- 실제로 한 것: 아래 1)~5) 그대로(`setsOf`·`v2Pending`·RMIN 8·RMAX 15). 백오프는 원래 W-- 고리가 RMIN 미만이면 무게를 내려서 따로 안 고침.
- v1 = 지금 버전 그대로 `v1/index.html`(https://jogong5-bot.github.io/Dumbell/v1/, 태그 v1-dumbbell). 같은 기록(data 브랜치) 씀.
- 사용자 요청: "hypertrophy 최적화, 세트 많이, 무게 너무 무거워 낮춰, 알고리즘·세트 수만, 외형 그대로".
- 근거(12/12~18 기록): 1세트를 10회 안팎 한계까지, 복합(type c) 백오프는 무게 고정이라 5~6회로 떨어짐(스모 24×11→8→5, 로우 19×8→5→5).
- 승인된 안(index.html, 화면 모양은 손대지 않음):
  1) 세트 수: 복합(c: sumo·rdl·row) 4세트, 고립(i: lateral·rcurl·rfly·curl·l2h) 5세트, f(crunch·wrist) 4세트. 지금 `SETS=3` 상수가 UI 여러 곳(1389 '추가 세트 4번째' 카드, 1615 남은 세트, 1953~1962 addK, 2134, 2223, 2684, 2862)에 박혀 있음 → 운동별 기본 세트 수 함수로 바꾸고 '추가 세트'는 기본+1 로.
  2) 횟수 범위 RMIN 5→8, RMAX 12→15(RMAX_LIGHT 15→20). 1세트는 2회 남기기(RIR 2) 기준.
  3) 첫날 한 번만 기준 약 10% 낮춰 재시작(기존 `resetPending`/0.92 재설정 방식 참고, 날짜 표시로 1회만).
  4) 백오프: 복합도 무게 1~2kg 내려 모든 세트 8회 이상(1048 `need = type==='i' ? top.r : RMIN` 및 1064·1070 설명문 고치기).
  5) 진도(쉬면 낮춤·2번 미달 3% 낮춤 등)는 그대로.
- 끝나면: 기존 점검(tests/ 있으면) 돌리고, 폰 화면 네 크기 확인, `git push dumbell master:main`, docs/rules_detail.md 덤벨 절·CLAUDE.md 덤벨 줄 고치기, DECISIONS 한 줄.

# ✅ 완료 — 12/17 하루 마감에 답한 식단 기록 반영
- 다음 할 일: 추가로 실제 먹은 음식이나 몸무게를 보고하면 기존 식단 기록 절차로 추가.

# ▶ 덤벨 결과 카드 평가 멘트 — ✅ 완료 (12/12)

## 다음 할 일
- 없음 (결과 카드 문장 `cardVerdict` + 의미 단위 줄바꿈 `vBreak`·`wrapT` 12/12 배포)

## 보류함
- 실기기에서 바퀴 점선·알약·착지 느낌 확인
- 실기기에서 카드 공유(카톡) 확인
- 알고리즘 제안 3개(안 함): 4주마다 1세트 'RIR1까지' 재측정 / 24kg 정해진 횟수면 자동 템포 변경+재설정 / 최근 최고의 90% 바닥

## 주의
- 12/12 사용자: 지난 운동 평가 창 문구는 그대로(카드만 새 문장). 반동 의심(+10% 넘게 튄 세트 `jump`)은 카드에서 맨 먼저 판정, 그 운동은 PR에서 뺌. 멈춤 추천은 퍼포먼스만(휴식 길이 반영 안 함).
- 셰이더(WebGL)는 안 쓰기로 함(계산이 이미 가벼움).
- 두 앱 기본 키(12/06): `GDEF` Gemini·`TDEF` GitHub(없을 때만 자동). TDEF = 이 PC gh 로그인 토큰(모든 저장소 권한, 사용자가 위험 알고 선택). gh 로그아웃·재로그인하면 두 앱 백업이 멈춤 → 새 토큰으로 TDEF 교체.
- Dumbell 저장소는 공개 → `backup/*/` 올리지 말 것. `review/ux2/shots`·`tmp`는 .gitignore.
- 화면 시험: `python -m http.server 8765` + headless Edge(최소 폭 500 → 390 iframe). 배포 확인: `gh api repos/jogong5-bot/Dumbell/pages/builds/latest`
- 모의 실험 파일은 임시 폴더에만 있었음 — 다시 하려면 새로 만들어야 함.
- 결과물: 덤벨 https://jogong5-bot.github.io/Dumbell/ · Fool https://jogong5-bot.github.io/Dumbell/food/

지난 기록: design/handoff_history_1212.md
