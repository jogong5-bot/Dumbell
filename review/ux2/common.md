## 공통 규칙 (모든 작업자)
- 프로젝트: C:/Users/Administrator/orca/projects/fool. 프로젝트 CLAUDE.md에 두 앱의 의도·동작이 자세히 있음 — 먼저 읽기.
- 사용자는 비개발자, 아이폰 홈 화면 웹앱으로 씀(한 손 엄지, 라이트 테마). 설명은 한국어 쉬운 말.
- 맡은 파일 하나만 수정. git commit·push 금지(지휘자가 함). CLAUDE.md·HANDOFF.md 수정 금지.
- 새 라이브러리 금지, 기록(JSON) 형식·계산식 변경 금지, 수정 범위 최소.
- 확인: python -m http.server 8765 + headless Edge (경로 C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe, --headless=new --window-size=390,844 --virtual-time-budget=6000 --screenshot=...). 시험용 임시 파일은 review/ux2/tmp/ 안에만, 끝나면 지움. 스크린샷은 review/ux2/shots/ (커밋 안 함 — 지휘자가 정리).
- 끝나면 review/ux2/report-<앱>.md: 고친 항목마다 [무엇이 불편했나 / 어떻게 바꿨나 / 확인 방법·증거], 이미 고쳐져 있던 항목, 일부러 안 한 항목과 이유. 그다음 worker_done 보고(한 줄 요약 + 보고서 경로).
