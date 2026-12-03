# HANDOFF — 두 앱 UX 개선 2차 (2026-12-04)
목표 / 상태: 덤벨·Fool 쓰기 편하게 개선 후 배포 — 남은 필수 3개

## 지금 하던 일
- 팀 작업 중(계획 review/ux2/plan.md). 작업자 A Fool(dispatch ctx_6aec28313961, task-fool.md), B 덤벨(ctx_0d948781b316, task-dumbbell.md), 둘 다 Sonnet·jogong5.
- 사용자 지시(12-04): 계획·방향 선택에 "진행해" 묻지 말 것 → ~/.claude/CLAUDE.md·team 스킬 고쳐 커밋함.

## 남은 필수
1. 두 작업자 worker_done 받기 → report-*.md 확인
2. GPT 검수(reviewer, plan.md 체크리스트) → T gate 합격까지
3. 배포(git push dumbell master:main) + CLAUDE.md 앱 설명 갱신 + 커밋

## 보류함
- 음식 기록 없는 날 늦게 잰 몸무게의 음식분 추정(아이디어), 덤벨 알람 실기기 확인

## 주의할 점
- 화면 시험: python -m http.server 8765 + headless Edge. 배포 확인: gh api repos/jogong5-bot/Dumbell/pages/builds/latest
- Dumbell 저장소 공개 → backup/*/ 올리지 말 것. review/ux2/shots·tmp는 .gitignore
