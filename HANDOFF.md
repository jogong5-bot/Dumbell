# ✅ 완료 — 12/28 덤벨 운동 포스터(공유 창의 [결과 카드 | 포스터], 마지막에 고른 쪽을 기억)
- `drawPoster`·`loadPoster`. 큰 숫자 = 시간 세트가 절반 이상이면 버틴 초 합계, 아니면 총 볼륨. 바코드 막대 1개 = 1세트. 전부 그날 기록값. 그림은 `poster/`(직접 만든 3D, `design/poster/render.py` 블렌더 → `pack.py`), 큰 숫자 글꼴 Anton, 작은 글자는 Pretendard + Barlow Condensed(12/28 사용자 '세세한 폰트 너무 별로야' → 크기 셋·굵기 둘로 정리). 운동 이름을 바꾸면 `python -I design/poster/fonts.py pret barlow` 다시. 시험 `node design/poster/check.js`(기록 사본은 review/ux2/tmp/poster/d.json). 실제 아이폰 공유는 안 봄. 되돌리기: 이 커밋만 git revert 뒤 푸시.

# ✅ 완료 — 12/28 덤벨 하체(스모·루마니안)도 시간으로 + 마지막 세트 한계까지 + 버틴 초 합계로 그날 평가. 자세히 docs/review_1226.md 맨 끝
- 이어서 [둘 다]: 스모 첫날 18→20kg(`EX.sumo.tw`), 하체 박자 4→3초(`sec`). 다음 할 일: 없음. 띄운 버튼: [루마니안 22kg로]=`EX.rdl.tw`, [박자 2초로]=`sec`. 실제 아이폰에선 안 봄. 되돌리기: 해당 커밋만 git revert 뒤 푸시.

# ✅ 완료 — 12/27 덤벨 작은 운동 2·3세트 무게 백오프(8→7→6kg × 40초, 4kg 이하는 40→30→25초). `timeBo`, 자세히 docs/review_1226.md 맨 끝
- 배포 확인함(b81f207). 다음 할 일: 없음. 띄운 버튼: [더 많이 내려 줘]=`timeBo`의 `l.w / 8`, [맨몸도 점점 짧게]=같은 함수에서 맨몸(w=0) 시간 줄이기, [둘 다]. 실제 아이폰에선 안 봄. 되돌리기: 이 커밋만 git revert 뒤 푸시.

# ✅ 완료 — 12/27 덤벨 펌핑 타이머: 준비 3초, 진한 맥박 원 + 숫자가 같은 박자로 튐, 정렬 다시(왼쪽 선 하나 + 숫자는 눈으로 가운데)
- 다음 할 일: 없음. 띄운 버튼: [맥박 더 세게]·[숫자 더 크게]=`runPulse`·`runNum` 숫자만.

# ✅ 완료 — 12/26 덤벨: 한 칸씩 올리기 + 작은 운동 7개·맨몸 3개 시간 재기 + 한 손씩 좌우(6개) + 지난 나와 대결·1초 박자(목 포함) + 넥 컬 네 방향 배포(docs/review_1226.md)
> 옮긴 옛 기록: HANDOFF_OLD.md
- 다음 할 일: 없음. 아이폰 실제 박자 소리는 안 들어 봄. ⑤ 삼두·가슴 추가는 사용자가 고르면.

# ✅ 완료 — 12/25 덤벨 기록 0에서 다시 시작(완료 0 / 13, 첫 운동 프로그 펌프). 12/24 새 칸(localStorage `dumbbell-custom-v3`·GitHub `data3.json`)에서 기록을 비우고 시작 무게를 마지막 실력보다 살짝 가볍게 잡음(스모 스쿼트 23kg×10회, 로우 17kg×10회). 중간 버전 규칙·3세트 2회 남기기는 그대로
- 다음 할 일: 없음. 예전 333세트는 data.json·`/v1/` 페이지에 그대로(사본 backup/1224/data.json, git 제외). 되돌리기: 08daa55만 git revert 뒤 푸시. 몸관리 알림(food_nudge.py)은 꺼짐(아래 12/27 줄), 켜도 data3.json을 같이 셈.

# 끝난 것 — 12/24 덤벨 중간 버전 배포(3세트, 큰 운동 6~10회·작은 운동 10~15회·2회 남기기). 실제 기록으로 5세션 모의 시험 통과. 자세히는 CLAUDE.md 덤벨 절
- 다음 할 일: 없음(사용자가 써 보고 말하면 `loOf`·`hiOf`·`MID_K` 숫자만 고침). 띄운 버튼 [데드 3초 안내 계속 띄워 줘]·[작은 운동 더 가볍게]는 누르면 진행. 되돌리기: 이 커밋만 git revert 뒤 푸시 → 무거운 버전.


# 끝난 것 — 12/21 몸관리 코치(디코 닥달): buy-reminder/scripts/food_nudge.py 알림 6개(09:00·11:30·15:00·20:00·00:00 마감·일 22:00 주간)를 만들었다가 12/27에 전부 끔. 단백질 130g·kcal 1900·주 5일은 파일 맨 위 상수.
- **12/27 디코 알림 6개 전부 끔**(사용자 "몸관리 알림 다 꺼", 자정 마감 알림 답장이 시작). 다음 할 일 없음, 사용자가 말하기 전엔 다시 켜지 말 것. 되살리기: PowerShell `Get-ScheduledTask FoodNudge* | Enable-ScheduledTask`. 채팅으로 식단·몸무게 적기는 그대로 됨(식단·운동 기록·앱은 안 건드림).

# ✅ 완료 — 덤벨 근비대 버전(v2) 배포 a38b27d (v1 보관 2f3d2bb). 12/20 v2 기록은 새 저장 키·data2.json, 시작 무게 v1 마지막의 90%. 접은 폰 5세트 칸은 실제로 안 봄 — 사용자가 써 보고 말하면 손봄
- v1 = `v1/index.html`(https://jogong5-bot.github.io/Dumbell/v1/, 태그 v1-dumbbell). 같은 기록(data 브랜치) 씀.


# ✅ 완료 — 12/12 덤벨 결과 카드 평가 멘트(`cardVerdict`·`vBreak`·`wrapT`) 배포
- 보류함: 실기기에서 바퀴 점선·알약·착지 느낌 확인, 카드 공유(카톡) 확인

## 주의
- 12/12 사용자: 지난 운동 평가 창 문구는 그대로(카드만 새 문장). 반동 의심(+10% 넘게 튄 세트 `jump`)은 카드에서 맨 먼저 판정, 그 운동은 PR에서 뺌. 멈춤 추천은 퍼포먼스만(휴식 길이 반영 안 함).
- 셰이더(WebGL)는 안 쓰기로 함(계산이 이연 안 함).
- 두 앱 기본 키(12/06): `GDEF` Gemini·`TDEF` GitHub(없을 때만 자동). TDEF = 이 PC gh 로그인 토큰(모든 저장소 권한, 사용자가 위험 알고 선택). gh 로그아웃·재로그인하면 두 앱 백업이 멈춤 → 새 토큰으로 TDEF 교체.
- Dumbell 저장소는 공개 → `backup/*/` 올리지 말 것. `review/ux2/shots`·`tmp`는 .gitignore.
- 화면 시험: `python -m http.server 8765` + headless Edge(최소 폭 500 → 390 iframe). 배포 확인: `gh api repos/jogong5-bot/Dumbell/pages/builds/latest`
- 결과물: 덤벨 https://jogong5-bot.github.io/Dumbell/ · Fool https://jogong5-bot.github.io/Dumbell/food/

지난 기록: design/handoff_history_1212.md
