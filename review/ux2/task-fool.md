# 작업 A — Fool 식단 앱 UX (food/index.html만)
목표: review/ux/ux-final.md 의 '중간' 5~11번과 '낮음' 12~22번을 고침. 줄 번호는 예전 기준이라 코드에서 다시 찾을 것.
1. 항목마다 먼저 지금 코드에서 이미 고쳐졌는지 확인(높음 1~4는 고쳐짐. 7번 앱 업데이트는 일부 고쳐졌을 수 있음 — checkUpdate). 고쳐졌으면 보고서에 '이미 됨'.
2. 남은 것을 보고서의 '고칠 방법'대로, 앱의 '숫자 최소화(점진적 공개)' 의도를 지키며 고침. 예: 8번 빈 날은 '0'대신 '기록 없음' 같은 짧은 글, 10번은 홈에 작고 조용한 '백업 대기' 표시.
3. 9번 예시 기록: sample 기록에 작게 '예시' 표시, 예시를 고쳐 적으면 sample 빼서 진짜 기록으로(형식은 그대로 — sample 필드 삭제만).
4. 23~25번은 하지 않음(23은 의도 확인 필요, 24·25는 낮은 효과).
5. 바꾼 화면마다 390×844 스크린샷으로 확인. 콘솔 에러 0.
## 공통 규칙 (모든 작업자)
- 프로젝트: C:/Users/Administrator/orca/projects/fool. 프로젝트 CLAUDE.md에 두 앱의 의도·동작이 자세히 있음 — 먼저 읽기.
- 사용자는 비개발자, 아이폰 홈 화면 웹앱으로 씀(한 손 엄지, 라이트 테마). 설명은 한국어 쉬운 말.
- 맡은 파일 하나만 수정. git commit·push 금지(지휘자가 함). CLAUDE.md·HANDOFF.md 수정 금지.
- 새 라이브러리 금지, 기록(JSON) 형식·계산식 변경 금지, 수정 범위 최소.
- 확인: python -m http.server 8765 + headless Edge (경로 C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe, --headless=new --window-size=390,844 --virtual-time-budget=6000 --screenshot=...). 시험용 임시 파일은 review/ux2/tmp/ 안에만, 끝나면 지움. 스크린샷은 review/ux2/shots/ (커밋 안 함 — 지휘자가 정리).
- 끝나면 review/ux2/report-<앱>.md: 고친 항목마다 [무엇이 불편했나 / 어떻게 바꿨나 / 확인 방법·증거], 이미 고쳐져 있던 항목, 일부러 안 한 항목과 이유. 그다음 worker_done 보고(한 줄 요약 + 보고서 경로).
