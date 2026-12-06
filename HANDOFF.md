# HANDOFF — 두 앱 UX 개선 2차 (2026-12-04)
목표 / 상태: 덤벨·Fool 쓰기 편하게 개선 후 배포 — ✅ 완료 (63ddf8e 배포, GPT 검수 10점, 재작업 2회)
- 결과물(웹앱): 덤벨 https://jogong5-bot.github.io/Dumbell/ · Fool https://jogong5-bot.github.io/Dumbell/food/ (어디서나 열림)

## 12-05 추가: 디스코드로 식단·몸무게 기록 ✅
- `scripts/food_log.py`(add·weight·today·find·undo) — 사용법은 CLAUDE.md Fool '채팅(디스코드)으로 기록'. 12-04 왕만두, 12-05 몸무게 66.8·간식 4개(800kcal) 넣음.
- 사용자가 아이폰 홈 화면에서 Fool 지움 → 다시 추가 안내함. 기록은 GitHub에 있어 안전, 새로 추가하면 토큰 다시 넣어야 할 수 있음.

## 한 일
- 덤벨 5개: 세트 삭제·연결 해제 두 번 탭, ✓ 연타 방지 0.9초, 저장 실패 빨간 점, 경고 4.2초 (review/ux2/report-dumbbell.md)
- Fool 17개: ux-final 5~22번 (review/ux2/report-food.md). 23~25번은 안 함.
- 사용자 지시: 계획·방향 선택에 "진행해" 묻지 말 것 → ~/.claude/CLAUDE.md·team 스킬 반영됨.

## 남은 필수
- 없음

## 보류함
- 실기기 확인: Fool 업데이트 새로고침 미룸, 수정창 양 원통, ★ 양 버튼(탭 모드에서 다른 음식으로 가도 양 유지됨 — 거슬리면 1로 리셋)
- Fool ux-final 23(날짜 끝 89일 건너뜀 — 의도 확인), 24·25. 덤벨 후보: 되돌리기 후 다시 살리기, 첫 사용자 안내
- 음식 기록 없는 날 늦게 잰 몸무게의 음식분 추정(아이디어), 덤벨 알람 실기기 확인

## 주의할 점
- 12-06: 두 앱에 기본 키 넣음(`GDEF` Gemini·`TDEF` GitHub, 없을 때만 자동). TDEF = 이 PC gh 로그인 토큰(모든 저장소 권한) — 사용자가 위험 알고 선택. gh 로그아웃·재로그인하면 이 토큰이 죽어 두 앱 백업이 멈춤 → 새 토큰으로 TDEF 교체.
- 화면 시험: python -m http.server 8765 + headless Edge(최소 폭 500 → 390 iframe). 배포 확인: gh api repos/jogong5-bot/Dumbell/pages/builds/latest
- Dumbell 저장소 공개 → backup/*/ 올리지 말 것. review/ux2/shots·tmp는 .gitignore
