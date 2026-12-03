# HANDOFF — 덤벨: 홈 화면 앱이 예전 계정 주소라 최신화 안 됨 (2026-12-03)
목표 / 상태: 예전 계정 기록을 새 저장소로 합치고, 홈 화면 앱을 새 주소로 바꾸기 — ✅ 완료(내 쪽). 남은 건 사용자 아이폰 작업.

## 한 일
- 원인: 홈 화면 앱이 `4ynz8h6hzd-oss.github.io/Dumbell/`(예전 계정, 11-30 코드)로 추가돼 있었음. 기록도 그쪽 저장소에 저장되고 있었음.
- `scripts/merge_data.py`로 예전 저장소 data.json·food.json을 새 저장소(jogong5-bot) data 브랜치에 합침(운동 145세트, 음식 11, 몸무게 1). 백업은 `backup/`(git 제외).
- 전역 CLAUDE.md 2번: 되돌릴 수 있는 일은 백업 후 묻지 않고 진행. 7번: 일이 다 끝났으면 자동 새 탭 안 엶.

## 남은 필수
- 없음

## 보류함
- 사용자가 아이폰에서: 옛 덤벨(·Fool) 아이콘 지우고 `https://jogong5-bot.github.io/Dumbell/`(식단은 `/food/`)를 홈 화면에 추가 → 토큰 다시 입력(예전 계정 토큰이면 jogong5-bot에서 새로 발급 필요).
- 바꾸기 전에 옛 앱으로 더 기록했으면 `python scripts/merge_data.py` 한 번 더(같은 기록은 중복 안 됨).
- 휴식 끝 음성·음악 줄임 실기기 확인, Fool UX 중간 7·낮음 14(review/ux/ux-final.md).

## 주의할 점
- Dumbell 저장소는 공개 → 기록 백업은 절대 main에 올리지 말 것(backup/은 .gitignore).
- 화면 시험 후 msedge 남았는지 확인.
