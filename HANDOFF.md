# ✅ 완료 — 12/28 덤벨 타이머: 준비 3초(손 바꾸기도 3초)·맥박 진한 파란 원+숫자 같이 튐·왼쪽 선 정렬·숫자/팡/소리 박자 맞춤·작은 운동 세트마다 무게 내림
- 팡이 숫자 바뀌는 순간에 제일 커짐, 소리 어긋남 0.047→0.008초(이어폰 0.2초 늦어도 0.005초). 백오프: 8→7→6kg(12kg은 12→10→9)·30초 미만 버티면 1kg 더·4kg 이하는 시간 40→30→25초·맨몸은 그대로. 다음 할 일: 없음. 실제 아이폰·진짜 이어폰은 안 봄. 되돌리기: 해당 커밋만 git revert 뒤 푸시.

# ✅ 완료 — 12/28 덤벨 운동 포스터(공유 창의 [결과 카드 | 포스터], 마지막에 고른 쪽을 기억)
- `drawPoster`·`loadPoster`. 큰 숫자 = 시간 세트가 절반 이상이면 버틴 초 합계, 아니면 총 볼륨. 바코드·아래 운동 목록은 뺌(사용자 '둘 다'), 그 자리만큼 덤벨을 키움(`ZB`). 전부 그날 기록값. 그림은 `poster/`(직접 만든 3D, `design/poster/render.py` 블렌더 → `pack.py`), 큰 숫자 글꼴 Anton, 작은 글자는 Pretendard + Barlow Condensed(12/28 사용자 '세세한 폰트 너무 별로야' → 크기 셋·굵기 둘로 정리, '작은 글자 더 줄여' → 34·21·19px). 운동 이름을 바꾸면 `python -I design/poster/fonts.py pret barlow` 다시. 시험 `node design/poster/check.js`(기록 사본은 review/ux2/tmp/poster/d.json). 요일마다 색 하나(`PCOL`, 일요일=파랑)·내 사진 넣기(`grayPic`, 그 운동에만, 이 기기 `dumbbell-poster-pic`에만 저장·백업 안 함, 숫자·표는 맨 아래로). 얼굴만 꽉 찬 사진은 턱이 숫자에 가림. 실제 아이폰 공유는 안 봄. 되돌리기: 이 커밋만 git revert 뒤 푸시.

# ✅ 완료 — 12/28 덤벨 하체(스모·루마니안)도 시간으로 + 마지막 세트 한계까지 + 버틴 초 합계로 그날 평가. 자세히 docs/review_1226.md 맨 끝
- 이어서 [둘 다]: 스모 첫날 18→20kg(`EX.sumo.tw`), 하체 박자 4→3초(`sec`). 다음 할 일: 없음. 띄운 버튼: [루마니안 22kg로]=`EX.rdl.tw`, [박자 2초로]=`sec`. 실제 아이폰에선 안 봄. 되돌리기: 해당 커밋만 git revert 뒤 푸시.

# ✅ 완료 — 12/26 덤벨: 한 칸씩 올리기 + 작은 운동 7개·맨몸 3개 시간 재기 + 한 손씩 좌우(6개) + 지난 나와 대결·1초 박자(목 포함) + 넥 컬 네 방향 배포(docs/review_1226.md)
> 옮긴 옛 기록: HANDOFF_OLD.md
- 다음 할 일: 없음. 아이폰 실제 박자 소리는 안 들어 봄. ⑤ 삼두·가슴 추가는 사용자가 고르면.

# 끝난 것 — 12/25 덤벨 기록 0에서 다시 시작(새 칸 localStorage `dumbbell-custom-v3`·GitHub `data3.json`, 시작 무게 살짝 가볍게)
- 다음 할 일: 없음. 예전 333세트는 data.json·`/v1/` 페이지에 그대로(사본 backup/1224/data.json, git 제외). 되돌리기: 08daa55만 git revert 뒤 푸시. 몸관리 알림은 꺼짐(아래 12/27 줄).

# 끝난 것 — 12/24 덤벨 중간 버전 배포(3세트, 큰 운동 6~10회·작은 운동 10~15회·2회 남기기). 자세히는 CLAUDE.md 덤벨 절
- 다음 할 일: 없음(사용자가 써 보고 말하면 `loOf`·`hiOf`·`MID_K` 숫자만 고침). 되돌리기: 이 커밋만 git revert 뒤 푸시.

# 끝난 것 — 12/21 몸관리 코치(디코 닥달): buy-reminder/scripts/food_nudge.py 알림 6개를 만들었다가 12/27에 전부 끔. 단백질 130g·kcal 1900·주 5일은 파일 맨 위 상수.
- **12/27 디코 알림 6개 전부 끔**(사용자 "몸관리 알림 다 꺼"). 다음 할 일 없음, 사용자가 말하기 전엔 다시 켜지 말 것. 되살리기: PowerShell `Get-ScheduledTask FoodNudge* | Enable-ScheduledTask`. 채팅으로 식단·몸무게 적기는 그대로 됨(식단·운동 기록·앱은 안 건드림).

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
