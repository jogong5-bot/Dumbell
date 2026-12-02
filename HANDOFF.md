# HANDOFF — Fool 식단 앱: 키보드가 입력 시트 가리는 문제 (2026-12-02)

## 지금 하던 일
'＋직접' 시트가 처음 열 때 아이폰 키보드에 가려지던 문제 수정·main 배포(커밋 61472cc).
- `fitSheets()` (food/index.html, `fitBar` 아래): 키보드 높이만큼 열린 `dialog.sheet`에 marginBottom, maxHeight = 보이는 높이−8.
- visualViewport resize/scroll + 시트 focusin(즉시·0.3초 뒤)에서 실행, close 때 원래대로.
- 카드·고치기 시트에도 같이 적용됨.

## 다음 할 일
1. 사용자가 아이폰에서 '＋직접' 처음 열 때 kcal 칸이 보이는지 확인 → 아직 가려지면 어느 버튼인지(＋직접/✎) 물어보기.
2. (이전부터) 날 표시 버튼(단식했어요/덜 적었어요) 위치·느낌 피드백 기다리는 중.
3. (선택) 공백 28일 뒤 EMA 복귀 시 −40 늦음, 한 주 4일 누락 일부 통과 — 그대로.

## 주의할 점
- 진짜 아이폰 키보드로는 시험 못 함. Edge 헤드리스에서 innerHeight를 +300으로 속여 시트가 300px 올라가고 닫으면 풀리는 것만 확인.
- 앱 스크립트는 IIFE → 시험은 마지막 `})();` 앞에 코드 끼운 사본으로.
- 브라우저 확인: `msedge.exe --headless=new --dump-dom/--screenshot`.
- 배포 = `git push dumbell master:main`.
