# HANDOFF — Fool 오늘 몸무게 추정 확인 (2026-12-04)
목표 / 상태: Fool 앱 오늘 몸무게 추정이 맞는지 확인 — ✅ 완료 (코드 수정 없음)

## 지금 하던 일 (새 요청, 아직 시작 전)
- 사용자: "fool 앱 확인해바 어제 몸무게 쟀는데 오늘 몸무게 추정이 이게맞아??" → `git fetch origin data && git show FETCH_HEAD:food.json`로 기록 읽고 `food/index.html`의 `model()`·`wAM()`·EMA 추세로 오늘 표시값을 재현해 맞는지 판단, 틀리면 원인 설명 후 고침.

## 결과
- 12-03 23:10에 66.9 잼, 그날 음식 기록 0 → wAM 뺄 값 = 0.03×14시간 = 0.42 → 아침 기준 66.48 → 오늘(안 잰 날) 추세도 66.5 그대로. 설계대로 맞음.
- 한계: 그날 음식을 안 적어서 음식분(1000kcal당 0.35)은 안 뺌 → 실제로 먹었다면 아침 값은 더 낮을 수 있음.

## 남은 필수
- 없음

## 직전 일 (✅ 완료, ba6dec6 배포됨): 덤벨 휴식 끝 알람 재디자인

- 새 알람 '파란 테두리 숨결'(CSS만, 1.1초 박자): 화면 왼·오른·아래 가장자리 파란 빛 `.rglow`(위 22%부터, 위로 갈수록 흐려짐) + 운동 아이콘 칸 파랑·흰 아이콘·퍼지는 고리 + 무게×횟수 숫자 파랑↔검정 + 가운데 ✓ 고리. 옛 `.rflash`·0.4초 JS 토글(fl-on) 삭제.
- 맨 위 고착의 진짜 원인 후보: 휴식 끝나면 `.water`(fixed, 높이 100%, 초록 8%)가 맨 위까지 닿음 → 이제 rest-end에선 숨김. 맨 위에 닿는 고정 칸 0개 확인(headless 검사), theme-color 늘 흰색.

## 보류함
- (아이디어) 음식 기록이 하나도 없는 날 늦게 잰 몸무게는 평소 섭취량으로 음식분 추정 — 사용자가 원하면.
- 아이패드 실기기에서 맨 위 흰색 유지·알람이 멀리서 잘 보이는지 사용자 확인(약하면 .rglow box-shadow 진하게).
- 휴식 끝 음성·음악 줄임 실기기 확인, Fool UX 중간 7·낮음 14(review/ux/ux-final.md).

## 주의할 점
- 화면 시험: `python -m http.server 8765` + headless Edge(`C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe`) `--virtual-time-budget=6000`, 시작 전 localStorage `dumbbell-rest-run`={end: now-3000,total:60000} 넣는 임시 페이지(루트 `_t.html`, 끝나면 지움). Playwright MCP는 Chrome이 없어 안 됨.
- 배포: `git push dumbell master:main` 후 `gh api repos/jogong5-bot/Dumbell/pages/builds/latest`로 built 확인.
- Dumbell 저장소는 공개 → `backup/*/` 기록 백업은 올리지 말 것.
