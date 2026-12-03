# 과제: UX 점검 2 — 정보 보여주기
보고서: `review/ux/ux-2.md`
범위: 맨 위 날짜 줄(`dayLbl`), hero(몸무게 `Roll`, '아침 기준 추정'·탭 시 잰 값 `wDet`, 남은/먹은 kcal·`kDet`, 진행 막대), 코칭 한 줄(`coach()`), 영양소 막대·`macDet`, 그래프 띠(`drawChart`, 30일 창, 오늘 알약, 끌어 이동), 목록 요약 한 줄·펼치기(`listOpen`), 추세 시트(`openHist`, `chartW`, `chartK`), 앞날 예상(흐린 표시).
관점: 처음 보는 사람도 각 숫자가 무엇인지 아는지, 숫자 최소화 원칙과 실제 화면이 맞는지, 오늘/다른 날/앞날 구분이 분명한지, 색·회색 의미가 일관되는지, 그래프가 무엇을 말하는지 읽히는지, 탭해서 숨은 정보가 있다는 걸 알 수 있는지.
## 공통 규칙 (모든 작업자)
- 대상: `food/index.html` (Fool 식단 앱, 한 파일 ~1900줄, 빌드 없음). 앱 설명은 프로젝트 루트 `CLAUDE.md`의 "# Fool" 부분을 먼저 읽을 것.
- **코드 수정 금지.** 점검만. 결과는 맡은 보고서 파일 하나에만 씀. 다른 파일 만들지 말 것(시험용 사본·캡처는 `%TEMP%\uxN\` 안에).
- 사용자: 비개발자, 아이폰 홈 화면 앱으로 한 손(오른손 엄지)으로 씀. 원칙: 화면 숫자 최소화(점진적 공개), 오른쪽 아래 3×3 엄지 패드로 모든 입력.
- 화면 확인 방법 (Windows, Edge 헤드리스):
  - 앱 스크립트는 IIFE라 상태를 바꾸려면 **사본**을 만들고 마지막 `})();` 바로 앞에 시험 코드를 끼움(예: `sel=addDays(today(),-3); render();`, `act('weight')`, `openHist()`). 빈 localStorage면 샘플 데이터 60일이 자동으로 들어감.
  - 캡처: PowerShell 스크립트(.ps1)를 `powershell -NoProfile -ExecutionPolicy Bypass -File x.ps1`로 실행.
    `& 'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe' --headless=new --disable-gpu --user-data-dir='<임시폴더>\ud' --hide-scrollbars --force-device-scale-factor=2 --window-size=390,844 --virtual-time-budget=4000 --screenshot='<임시폴더>\a.png' 'file:///<사본 경로>'`
    DOM 확인은 `--dump-dom ... | Out-File -Encoding utf8 out.txt` (Git Bash에서 바로 실행하면 출력이 비어 나옴 → 반드시 PowerShell 경유).
  - 작은 화면 375×667(아이폰 SE), 큰 화면 430×932도 필요한 만큼.
- 문제 하나마다 **증거 필수**: 코드 줄 번호(`food/index.html:123`) 또는 캡처 파일 경로 + 무엇이 보였는지. 추측은 "추측"이라고 표시.
- 보고서 형식 (한국어, 쉬운 말, 문제 최대 10개, 심각도 높은 순):
  ```
  # UX 점검 N — <영역>
  ## 1. <문제 한 줄>  [심각도: 높음|중간|낮음]
  - 위치: food/index.html:줄 (함수명)
  - 증거: <캡처 경로 또는 코드 근거, 실제 확인한 내용>
  - 왜 불편: <사용자 입장 한두 줄>
  - 고칠 방법: <구체적 제안 한두 줄, 수정 범위 작게>
  ```
  심각도: 높음 = 기록이 틀리거나 잃거나 막힘·자주 헷갈림, 중간 = 자주 쓰는데 번거로움, 낮음 = 다듬기.
  끝에 "## 잘 된 점" 3줄 이하.
- 끝나면 worker_done 보고: 보고서 경로 + 문제 개수(높음/중간/낮음) 한 줄.
