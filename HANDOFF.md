# ⏸ 배포 대기 — 12/29 운동 화면 패드의 되돌리기·목록 단추에 글자 붙임(식단 화면과 같게)
- index.html `.kl`. 네 화면·check_again·check_timer 통과. **아직 안 올림**: 앞 커밋(음성 안내 9dd5706)도 안 올라가 있어 같이 나감 → `git push dumbell master:main`. 되돌리기: 이 커밋만 git revert.

# ✅ 완료 — 12/29 덤벨 음성 안내: 지하철 안내 방송 같은 여자 목소리로 인사부터 종료까지(문장 282개), 목록 창에 '음성 안내' 켜고 끄기
- 자세히 CLAUDE.md 덤벨 '음성 안내'. 시험 `node scripts/check_voice.js`. 진짜 아이폰에선 안 들어 봄. 다음 할 일: 없음. 띄운 버튼: [말 좀 줄여 줘]=`runVoice`의 breath·form·more·good 과 `talk`의 tip 빼기 / [남자 목소리로]=`scripts/voice.py` VOICE 바꿔 다시 받기(약 4,500자). 되돌리기: 이 커밋만 git revert 뒤 푸시.

# ✅ 완료 — 12/28 덤벨 리스트 롤러 한 세트 = 왼손 위 → 왼손 아래 → 오른손 위 → 오른손 아래(3초씩 두고 이어서)
- 번마다 20초부터 5초씩 40초까지, 차면 +1kg. 첫날 5kg, 마지막 세트는 네 번 다 한계까지. `EX.wrist`의 `dirs`·`hand`(r은 한 손 위+아래 합 = `srOf(sec, ex)`), 나누기 전 기록은 초 비교에서 뺌(`hasD`). 시험 `node scripts/check_timer.js`. 배포 확인됨. 다음 할 일: 없음. 진짜 아이폰에선 안 봄. 띄운 버튼: [왼손·오른손 번갈아]=`dirs` 순서(왼위·오위·왼아래·오아래) / [30초부터]=`tLo` 30·`tTop` 60. 되돌리기: 이 커밋만 git revert 뒤 푸시.

# ✅ 완료 — 12/28 덤벨 로우(등)도 시간으로: 첫날 15kg × 40초, 3초 박자(당기고·내리고), 왼쪽→오른쪽, 마지막 세트 한계까지. 13개 전부 시간
- `EX.row` 한 줄(`time`·`tw`·`sec`·`beat`). 시험 `node scripts/check_timer.js`. 옛 횟수 기록은 남고 비교는 시간 기록끼리만. 배포 확인됨. 다음 할 일: 없음. 진짜 아이폰에선 안 봄. 띄운 버튼: [17kg로 시작]=`EX.row.tw` 17 / [박자 더 빠르게]=`EX.row.sec` 2 / [둘 다]. 되돌리기: 커밋 20d2a0b만 git revert 뒤 푸시.

# ✅ 완료 — 12/28 덤벨 '한 번 더' 버튼: 끝낸 운동을 다음 목표로 바로 또(패드 왼쪽 아래, `againK`·`startAgain`). 시험 `node scripts/check_again.js`
- 이틀을 안 쉬었어도 지난 목표를 채웠으면 올림, 같은 날 또 하면 그대로(`restHold`). 완료 수·바퀴는 안 바뀜. 세트를 안 넣고 넘기거나 되돌리기를 누르면 취소. 4번째 추가 세트는 끝나면 세트 목록 줄로 옮김. 다음 할 일: 없음. 진짜 아이폰에선 안 봄. 띄운 버튼: [같은 날도 올려 줘]=`restHold`. 되돌리기: 이 커밋만 git revert 뒤 푸시.

# ✅ 완료 — 12/28 덤벨 시간 재기: 누른 기록 1초 빼기(`RUN_TAP`) + 신기록 3초↑ + 앞 세트도 목표 넘겨 재기(`run.ov`, 30초 안 누르면 목표만큼) + 10초 넘게 더 버티면 다음 목표 +10초 + 한 손 마지막 세트 양쪽 한계. 시험 `node scripts/check_timer.js`
- 12/28 ✅ 톡(아이폰 진동) 조각을 뺌: 아이폰이 확정 버튼의 첫 톡을 버리던 까닭(사용자 '두 번 눌러야 돼'는 허브에서 한 말). 시험 `node ../style-library/check_tap.js`. 진짜 아이폰 확인 전. 12/28 저녁 한 번 더 버튼과 같이 올림. 되돌리기 = ../style-library/haptic.json 의 '_뺀 앱' 에서 이 앱 줄을 밖으로 옮기고 `python -I haptic.py <앱>`(또는 이 커밋 revert).
- 12/28 키 칸(덤벨 토큰, Fool 토큰·AI 키): 비면 흔들고, 틀린 토큰이면 저장 안 하고 칸을 다시 엶(`shakeNo`). 배포 확인. 시험 ../tiktok-check/scratch/press/test.js
- 다음 할 일: 없음. 실제 아이폰에선 안 봄. 바꾸기 전 기록엔 눌러 끝낸 세트가 없어 옛 기록과 어긋남 없음. 되돌리기: 이 커밋만 git revert 뒤 푸시.

# ✅ 완료 — 12/28 덤벨 운동 결과 = 맹수 포스터 하나(결과 카드·덤벨 포스터·불꽃·내 사진 전부 없앰)
- `drawBeast`, 그림 `python -I design/poster/beast.py`, 글꼴 `python design/poster/fonts.py`, 시험 `node design/poster/check.js`(`review/ux2/tmp/poster/out_*.png`, '점 비교'는 색 1단계 차이라 괜찮음). 동물은 결과마다 다름(`RES`·`kindOf`, CLAUDE.md), AI로 새로 그림(틱톡 화면은 작고 주인 미확인이라 안 씀). 평가는 그림 안(첫 문장)+창 아래. 오른쪽 위는 결과 한 단어만(`result.webp`), 요일은 'O운완'에만. 배포 확인됨. 다음 할 일: 없음. 실제 아이폰 공유는 안 봄. 띄운 버튼: [금운완 대신 금요일로] / [결과도 한글로](WIN→승리처럼, `beast.py` 글자 새로 깎기) / [둘 다].

> 옮긴 옛 기록: HANDOFF_OLD.md

# 끝난 것 — 12/21 몸관리 코치(디코 닥달): buy-reminder/scripts/food_nudge.py 알림 6개를 만들었다가 12/27에 전부 끔. 단백질 130g·kcal 1900·주 5일은 파일 맨 위 상수.
- **12/27 디코 알림 6개 전부 끔**(사용자 "몸관리 알림 다 꺼"). 다음 할 일 없음, 사용자가 말하기 전엔 다시 켜지 말 것. 되살리기: PowerShell `Get-ScheduledTask FoodNudge* | Enable-ScheduledTask`. 채팅으로 식단·몸무게 적기는 그대로 됨(식단·운동 기록·앱은 안 건드림).

