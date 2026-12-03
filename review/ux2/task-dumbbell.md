# 작업 B — 덤벨 운동 앱 UX (index.html만)
목표: 앱 의도를 이해하고, 실제 쓰는 방식에 맞는 개선 4~6개를 스스로 골라 구현.
사용자 사용 방식(인터뷰): 쉬는 동안 폰을 바닥·거치대에 두고 멀리서 '끝났는지'만 봄. 세트 저장 직후 바로 다음 세트를 시작하는 경우가 많음(휴식 자주 건너뜀). 차분한 코치 같은 음성 안내를 좋아함(딱딱한 건 싫음). 무음 스위치는 따름.
1. index.html을 읽고 불편·헷갈림·실수 위험(기록이 잘못 저장·삭제될 위험 우선), 엄지 조작, 멀리서 보기, 첫 사용자 이해 관점에서 후보 8~10개를 뽑아 효과 큰 4~6개 선택(보고서에 뽑은 후보 전부와 고른 이유).
2. 하지 말 것: 진도·추천 무게·백오프·피로 모델·exRate 계산 변경, data.json 필드 변경, 방금 재디자인한 휴식 끝 알람(.rglow·horn·say·rest-alarm)과 맨 위 고정 칸 규칙(맨 위에 닿는 position:fixed 요소 금지) 변경, 큰 화면 구조 개편.
3. 바꾼 화면마다 390×844 스크린샷으로 확인(휴식 화면 시험은 localStorage dumbbell-rest-run={end:now-3000,total:60000} 넣는 임시 페이지). 콘솔 에러 0.
## 공통 규칙 (모든 작업자)
- 프로젝트: C:/Users/Administrator/orca/projects/fool. 프로젝트 CLAUDE.md에 두 앱의 의도·동작이 자세히 있음 — 먼저 읽기.
- 사용자는 비개발자, 아이폰 홈 화면 웹앱으로 씀(한 손 엄지, 라이트 테마). 설명은 한국어 쉬운 말.
- 맡은 파일 하나만 수정. git commit·push 금지(지휘자가 함). CLAUDE.md·HANDOFF.md 수정 금지.
- 새 라이브러리 금지, 기록(JSON) 형식·계산식 변경 금지, 수정 범위 최소.
- 확인: python -m http.server 8765 + headless Edge (경로 C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe, --headless=new --window-size=390,844 --virtual-time-budget=6000 --screenshot=...). 시험용 임시 파일은 review/ux2/tmp/ 안에만, 끝나면 지움. 스크린샷은 review/ux2/shots/ (커밋 안 함 — 지휘자가 정리).
- 끝나면 review/ux2/report-<앱>.md: 고친 항목마다 [무엇이 불편했나 / 어떻게 바꿨나 / 확인 방법·증거], 이미 고쳐져 있던 항목, 일부러 안 한 항목과 이유. 그다음 worker_done 보고(한 줄 요약 + 보고서 경로).
