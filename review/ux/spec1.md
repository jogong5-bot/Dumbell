# 과제: UX 점검 1 — 입력 흐름
보고서: `review/ux/ux-1.md`
범위: 3×3 엄지 패드(`renderPad`, `act`, 길게 누르기 전날·다음날), ★자주 원통(`favMove`, 양 눈금자, 취소), 몸무게 입력 모드(오도미터·조그·✓ 저장·지우기), ＋직접 시트(`openMan`, kcal→단백질→이름), ✎ 글 → AI 추정 카드(`callAI`, 실패·키 없음 처리), 사진 입력, 되돌리기·지우기 토스트, 예상대로(`planLeft`), 수정 시트(가로 양 원통), 날 표시 버튼(단식/덜 적었어요).
관점: 엄지 하나로 닿는지·누를 칸 크기(44px 이상), 잘못 눌렀을 때 되돌릴 수 있는지, 지금 무슨 모드인지 알 수 있는지, 기록됐다는 피드백(소리·토스트·화면 변화), 단계 수(가장 흔한 기록이 몇 번 탭인지), 키보드가 가리는지.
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
