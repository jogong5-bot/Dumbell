# HANDOFF — 덤벨: 휴식 끝 반짝임 다시 디자인 (2026-12-04)
목표 / 상태: 휴식 끝 알람을 예쁘게 다시 디자인 + 맨 위 상태 표시줄 파랑 고착 해결 — 남은 필수 2개

## 지금 하던 일 (사용자 새 요청, 아직 시작 전)
- "위(상태 표시줄)가 아직도 안 깜빡이고 계속 파랑. 깜빡이며 흰 글자로만 바뀌니 안 예쁨(aesthetic 아님). 지금 운동 아이콘(#exTile)도 같이 깜빡여야 할 듯. 브레인스톰해서 바꿔줘."
- 현재 코드(01476e0): `.rflash`(position:fixed 전체 덮개, z9) — `setThemeColor()`가 0.4초마다 body `fl-on` 토글 → fl-on일 때만 visibility:visible·opacity .85 파랑. 켜질 때 #exName·#nums·#delta 흰 글자(z10). theme-color는 늘 #FFFFFF.
- 시도 이력: ① opacity 애니메이션 → 맨 위 초록 고착 ② 배경 알파 토글+theme-color 토글 → 파랑 고착 ③ visibility로 숨김 → 그래도 파랑 고착. 결론: 아이패드 홈 화면 앱은 맨 위 색을 실시간으로 안 따라감(한 번 칠하면 유지로 추정).

## 남은 필수
1. 맨 위 고착 해결: 최소한 늘 흰색(사용자 1순위). 위쪽 화면에 고정(fixed) 덮개를 두지 않기 — 예: 덮개를 fixed 대신 다른 방식(본문 배경·각 카드 색 전환, 또는 top을 몇 px 내림)으로. 실기기 확인은 사용자.
2. 알람 디자인 브레인스톰 → 하나 골라 구현(사용자가 맡김, 묻지 말고 진행): 운동 아이콘 포함, 단순 흰 글자 반전 말고 보기 좋게(예: 파란 물결/테두리 빛, 숫자·아이콘이 파랑으로 숨쉬듯, 가운데 ✓ 버튼 중심 퍼짐 등). 멀리서도 끝난 게 보여야 함(메모리: 멀리서 끝났는지만 봄, 계속 울리는 알람 싫어함).

## 보류함
- 휴식 끝 음성·음악 줄임 실기기 확인, Fool UX 중간 7·낮음 14(review/ux/ux-final.md).

## 주의할 점
- 화면 시험: `python -m http.server 8765` + headless Edge `--virtual-time-budget=6000/6400`(반짝임 두 단계), 시작 전 localStorage `dumbbell-rest-run`={end: now-3000,total:60000} 넣는 임시 페이지. 끝나면 msedge(--headless)·http.server 정리.
- 배포: `git push dumbell master:main` 후 `gh api repos/jogong5-bot/Dumbell/pages/builds/latest`로 built 확인. CLAUDE.md 휴식 화면 줄도 같이 갱신.
- Dumbell 저장소는 공개 → `backup/*/` 기록 백업은 올리지 말 것.
