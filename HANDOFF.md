# HANDOFF — 덤벨: 휴식 끝 소리·반짝임 강화 (2026-12-03)
목표 / 상태: 휴식 끝을 놓치지 않게(소리 크게 + 화면 반짝) — ✅ 완료 (배포 1ac1d10)

## 한 일
- 덤벨 `index.html`: 휴식 끝 에어혼 '빠-빠-빠암!'(`horn()`, 처음 소리보다 평균 음량 약 15배, 최고점 0.97) + 다음 세트 저장까지 화면 전체 초록 반짝임 계속(`rest-alarm`).
- 그 전: Fool 기록 안전 UX 높음 4개 완료(5a56e04).

## 남은 필수
- 없음

## 보류함
- 사용자가 아이폰으로 실제로 들어 보기. 그래도 노래에 묻히면: 설정에 '음악 멈추고 크게 울림' 스위치(`navigator.audioSession.type='playback'` — 무음 스위치도 무시하지만 듣던 음악이 멈춤, 실기기 확인 필요).
- 화면 잠금·다른 앱일 땐 소리 불가(Web Push 서버 필요).
- Fool UX 중간 7·낮음 14(review/ux/ux-final.md 5~25번), Edge 시험 스크립트를 scripts/로 저장.

## 주의할 점
- 소리 크기 측정: Edge를 DevTools 프로토콜로 몰기(node, C:\Users\Administrator\AppData\Local\Temp\wtest\db\cdp.mjs + test.js). --virtual-time-budget에선 OfflineAudioContext가 안 끝남. 시험 후 wtest Edge 프로세스 꼭 종료.
- 사용자 취향: 휴식 끝은 '계속 울리는 알람' 말고 크게 한 번 + 화면으로 확 드러내기.
