# HANDOFF — Fool: UX 점검 '높음' 4개 고치기 (2026-12-03)
목표 / 상태: review/ux/ux-final.md의 높음 4개 수정 — 남은 필수 4개 (사용자 승인 "ㄱㄱ" 받음)

## 지금 하던 일
- UX 전체 점검 끝(팀 검수 9점, 커밋 3d41370). 결과 `review/ux/ux-final.md` 25개(높음 4·중간 7·낮음 14).
- 그 전에: 몸무게 '기상 직후' 환산 배포(937e6c9, `wAM()`), 요약 줄 메인 음식 맨 앞(05cb79c).

## 남은 필수 (food/index.html, ux-final.md 1~4번에 위치·고칠 방법 있음)
1. 몸무게 지우기 → 알림에 되돌리기(지운 값·t 보관) (쉬움)
2. 패드 되돌리기 → 보고 있는 날(sel)에 추가한 것만 (쉬움)
3. AI·사진 카드에서 칸 덜 채운 음식이 말없이 빠짐 → 표시·그 칸으로 이동, 빼려면 × (보통)
4. 입력 도중 날짜 바뀌면 다른 날 저장 → 입력 열 때 날짜 기억해 그날에 저장 (보통)
- 4개가 관련된 수정(기록 안전)이라 묶어서 하되, 하나씩 확인. 끝나면 CLAUDE.md Fool 설명 갱신·커밋·`git push dumbell master:main`.

## 보류함
- 중간 7·낮음 14(ux-final.md 5~25번), AI 나트륨으로 다음날 물 보정, Edge 시험 스크립트를 scripts/로 저장.

## 주의할 점
- 시험: 앱 사본 마지막 `})();` 앞에 시험 코드 → Edge 헤드리스는 **PowerShell 경유**(.ps1 + `-ExecutionPolicy Bypass`, Git Bash 직접 실행은 출력 빈칸), `--dump-dom | Out-File -Encoding utf8`.
- 예: `%TEMP%\..\wtest\run.ps1` 형식 참고(C:\Users\Administrator\AppData\Local\Temp\wtest).
