# 지난 HANDOFF 기록

## 12/12 정리 전 HANDOFF 원문

# HANDOFF — 덤벨 결과 카드 평가 멘트 (2026-12-12)
목표 / 상태: ✅ 완료 — 결과 카드 평가 문장(상황별 `cardVerdict`) + 의미 단위 줄바꿈(`vBreak`·`wrapT`) 12-12 배포
- 12-12 사용자: 지난 운동 평가 창 문구는 그대로 둠(카드만 새 문장). 카드에도 반동 의심(+10% 넘게 튄 세트 `jump`) 판정을 맨 먼저 넣고 그 운동은 PR에서 뺌 — 운동 중 토스트·오늘 현황·지난 운동 평가엔 원래 있었음.
- 결과물(웹앱): 덤벨 https://jogong5-bot.github.io/Dumbell/ · Fool https://jogong5-bot.github.io/Dumbell/food/ (어디서나 열림)
- 셰이더(WebGL)는 안 쓰기로 설명함(계산은 이미 가벼움). 세부는 CLAUDE.md '바퀴 손맛'.
- 12-12 사용자 결정: 멈춤 추천은 퍼포먼스만(휴식 길이 반영 안 함). 보류함: 실기기에서 점선·알약·착지 느낌 확인
- 12-08: 운동 종료·공유 카드(f307609) + 진도 알고리즘(8286062) ✅
- 12-08 보류함: 실기기에서 카드 공유(카톡) 확인 대기 · 알고리즘 제안 3개(안 함): 4주마다 1세트 'RIR1까지' 재측정 / 24kg 정해진 횟수면 자동 템포 변경+재설정 / 최근 최고의 90% 바닥
- 모의 실험 파일은 임시 폴더(scratchpad)에만 — 다시 하려면 새로 만들어야 함

## 주의할 점
- 12-06: 두 앱에 기본 키 넣음(`GDEF` Gemini·`TDEF` GitHub, 없을 때만 자동). TDEF = 이 PC gh 로그인 토큰(모든 저장소 권한) — 사용자가 위험 알고 선택. gh 로그아웃·재로그인하면 이 토큰이 죽어 두 앱 백업이 멈춤 → 새 토큰으로 TDEF 교체.
- 화면 시험: python -m http.server 8765 + headless Edge(최소 폭 500 → 390 iframe). 배포 확인: gh api repos/jogong5-bot/Dumbell/pages/builds/latest
- Dumbell 저장소 공개 → backup/*/ 올리지 말 것. review/ux2/shots·tmp는 .gitignore
