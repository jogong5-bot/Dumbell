# fool — 덤벨(운동)·Fool(식단) 두 앱 규칙

자세히: docs/rules_detail.md (두 앱의 기능·계산식·화면 동작·데이터 필드 전부, 줄이기 전 원문). 기능을 고치기 전엔 그 절을 먼저 읽음.
- 덤벨 절: 데이터 필드·`REAL_FROM`·예시 / 무한 사이클·바퀴 이어가기(`startLap`·`volAdvice`·`lapBound`)·돌아가기(`backBtn`) / 세트 구성·1세트 진도(`suggestAt`·`nudge`)·목표 속도 / 휴식 화면·음성·차임(`rest-alarm`) / 실수 방지 / 운동 종료·결과 포스터(`cardData`·`duel`·`dayLine`·`drawBeast`)
- Fool 절: 패드 입력·★ 원통(`Drum`·`favMove`)·몸무게 오도미터 / 날짜 이동·그래프(`runStrip`·90일 고리)·🧲 자석(`MAG`) / 기록 안전 / 효과음 / 채팅 기록 / 기록 필드 / 계산(`model`·`wAM`·`coach`) / UX 2차(12-04)

## 공통
- 둘 다 한 파일 앱(빌드 없음): 덤벨 루트 `index.html`, Fool `food/index.html`. 저장소 jogong5-bot/Dumbell(공개, 이 폴더 원격 이름 `dumbell`), `main`에 푸시하면 GitHub Pages로 바로 배포(`git push dumbell master:main`).
  - 덤벨 https://jogong5-bot.github.io/Dumbell/ · Fool https://jogong5-bot.github.io/Dumbell/food/
- 기록은 `data` 브랜치(Pages 빌드를 일으키지 않게 main과 분리): 덤벨 `data3.json`(12/24~, 그 전은 `data.json`·`data2.json`), Fool `food.json`. 같은 출처라 GitHub 토큰(`dumbbell-gh-token`)을 같이 씀.
  - 분석할 때: `git fetch dumbell data && git show FETCH_HEAD:data3.json`(Fool은 `food.json`).
- 효과음: 같은 Web Audio 합성(`SFX`), 설정 키 공유(`dumbbell-sound`, `dumbbell-sound-mix`).
- 홈 화면 앱은 돌아올 때 파일을 다시 받아 바뀌었으면 새로고침(`checkUpdate`) — 글 쓰는 중·몸무게 모드·열린 창·공유 창이면 미룸.

## 덤벨
- 세트 1개 = `data.json` 1줄. 필드 뜻(ex·w·r·T·P·Pr·R·C·q·sk…)은 rules_detail. 추정10RM = w×(30+r)÷40.
- 진짜 기록은 2026-11-23부터(`REAL_FROM`). 그 전 날짜는 가짜 → 앱이 예시로 바꾸고 GitHub에서 받을 때도 버림. 예시 데이터(sample)는 GitHub에 안 올림.
- **지금 첫 화면 = 중간 버전(12/23 사용자 [중간 버전으로 바꿔 줘]: 무거우면 관절, 횟수 많으면 피로)**: 3세트, 복합 6~10·고립 10~15(5kg 이하 8부터)·초경량 8~15(`loOf`·`hiOf`), 매 세트 2회 남기기, 운동마다 `MID_TS` 뒤 첫 세션은 마지막의 95%로 새 기준(`midPending`, 세트에 R·M 표시), 24kg로도 남으면 3초 내리기. **12/24 기록 새로 시작(사용자)**: localStorage `dumbbell-custom-v3`, GitHub `data3.json`(동기화 `dumbbell-gh-sync3`), 시작 무게 = 마지막 실력의 95%(EX.start), `midPending`은 새 기록에선 안 걸림. 무거운 버전은 `v1/`(그 전 기록, `dumbbell-custom-v1`·`data.json`). 가벼운 v2는 `v2/index.html`에 보관(기록 `data2.json` 따로). v2 설명은 rules_detail 맨 끝.
- **12/28 하체도 시간(사용자)**: 스모(20kg부터)·루마니안(24kg)은 3초 박자로 40→60초, 로우(등)도 같게(15kg부터, 한 손씩) → 이제 13개 전부 시간, 횟수로 세는 운동 없음. 리스트 롤러는 한 세트에 네 번(왼손 위·아래 → 오른손 위·아래, 20→40초씩, `dirs`·`hand`). 목 2개를 뺀 시간 운동은 마지막 세트를 한계까지(`openSet`, 세트에 `m`=1) → 그날 평가는 버틴 초 합계를 지난번과 비교(`holdCmp`·`holdDay`). 앞 세트도 누를 때까지 재고(`run.ov`, `RUN_OVER` 30초 안 누르면 목표만큼 저장) 다음 목표 +5초, 10초 넘게 더 버티면 +10. 누른 세트는 1초 뺌(`RUN_TAP`), 신기록은 3초↑. 자세히 docs/review_1226.md 맨 끝.
- 진행: 13개 운동 무한 사이클(날짜 바뀌어도 이어서). 1세트 = 탑세트(진도 판단), 2세트부터 = 백오프(실제 결과×휴식 반영 피로 모델). 진도·목표 속도(`exRate`)·장비 한계(24kg `MAX_W`) 계산은 rules_detail.
- 사용자 결정(12-12): 멈춤 추천·볼륨 경고는 퍼포먼스만 보고 휴식 길이는 안 봄.
- 사용자 결정(12/28): 운동 결과는 맹수 포스터 하나만(`openCard`→`drawBeast`; 예전 카드·포스터·불꽃·내 사진은 없앰). `kindOf`: 신기록 있으면 사자 빨강 BEST, 아니면 지난번 나와 대결(이김 표범 라임 WIN·비김 곰 노랑 DRAW·짐 늑대 파랑 LOST·견줄 기록 없음 표범 주황 DONE). 새 한글 문구를 쓰면 `python design/poster/fonts.py`. '오늘 평가'(`cardVerdict`)는 그림 안(첫 문장)과 창 아래에, 문장으로·숫자 근거로·존댓말. 동물은 AI로 새로 그림(`design/poster/src/`).
- 실수 방지: 세트 삭제·GitHub 연결 해제·운동 종료는 두 번 탭(3초 안).
- **음성 안내(12/29 사용자 '많이많이, 지하철 내레이션같이')**: 인사·운동 이름·무게·목표·셋둘하나·절반·10초·한계 응원·기록·휴식·종료까지 안내 방송 말투(존댓말)로. 문장 282개 = `voice/pack.bin`(ElevenLabs '정미래', `scripts/voice.py`의 `L`을 고치고 다시 실행 — 글자 수가 한 달치에서 빠짐, 이용권은 2027-01-27까지). 앱은 `say`(모아서 한 번에)·`talk`(휴식)·`runVoice`(재는 동안)·`vLay`(안 겹치게). 끄기는 목록 창 '음성 안내'. 기계 음성 speechSynthesis는 안 씀. 새 운동·새 문구를 넣으면 `L`에도. 시험 `node scripts/check_voice.js`.
- 아이폰 함정: 상태 표시줄 색이 화면 맨 위 고정 칸에서 굳으므로 맨 위엔 고정 칸을 두지 않음, theme-color는 늘 흰색.

## Fool
- 입력은 전부 오른쪽 아래 3×3 엄지 패드(덤벨과 같은 자리·모양). 라이트 테마 고정, 강조색 주황 #F26B1D. 화면 숫자는 최소로(탭하면 자세히).
- 기록 필드(foods·weights·deleted, src 종류, 날 표시 fast·under)와 샘플 데이터 규칙은 rules_detail '기록'.
- 계산은 기록에서 매번 다시(`model()`): 몸무게는 '기상 후 소변 직후'로 환산(`wAM`), 추세 EMA 10%, 소모량 28일 창, 코칭(`coach()`)은 몸무게 기준 우선. 식은 rules_detail '계산'.
- AI는 브라우저에서 직접(`callAI`): 키가 `sk-ant-`면 Claude, 아니면 무료 Gemini(`GMODELS` 차례로). 같은 음식은 사용자가 예전에 적은 값 우선.
- 채팅(디스코드)으로 기록: "66.5kg", "점심에 김치찌개 먹었어" 같은 말이면 바로 `python scripts/food_log.py`
  - `weight 66.5` / `add '[{"name","amt","kcal","p","c","f"}]'`(kcal·영양소는 Claude가 추정, 먼저 `find 이름`으로 예전 값이 있으면 그 값) / 끼니 시각 `--at 12:30`, 다른 날 `--date` / 지우기 `undo <id>`.
  - 답엔 넣은 것 + 그날 합계 1~2줄.
- 기록 안전: 되돌리기는 보고 있는 날에 추가한 묶음만(`lastFor`), 입력 창은 연 순간의 날짜에 저장(오늘이 아니면 창 맨 위에 표시).
- 손맛 조정: 주소 끝 `?tune` → 🧲 패널(값은 기기 localStorage `food-mag`).
