"""결과 포스터 글꼴을 쓰는 글자만 남겨 poster/{big,ko-700,en-700}.woff2 로. python design/poster/fonts.py   (전부 OFL, 원본은 design/poster/fonts/ — git 제외)
big = 요일+운완(Black Han Sans), ko-700 = 종이 칸 글(Pretendard, index.html 에 나오는 한글 전부 → 운동 이름·문구를 바꾸면 다시), en-700 = 숫자·날짜(Barlow Condensed)"""
import re, subprocess, sys
from pathlib import Path
from fontTools.ttLib import TTFont
H = Path(__file__).resolve().parent; R = H.parent.parent
han = "".join(sorted(set(re.findall(r"[가-힣]", (R / "index.html").read_text(encoding="utf-8"))))); asc = "".join(map(chr, range(32, 127))) + "–—·×−"
for src, out, tx in (("BlackHanSans.ttf", "big", "월화수목금토일운완"), ("pret-700.otf", "ko-700", han + asc), ("barlow-700.ttf", "en-700", asc)):
    o = R / "poster" / (out + ".woff2")
    subprocess.run([sys.executable, "-m", "fontTools.subset", str(H / "fonts" / src), "--text=" + tx, "--flavor=woff2", "--layout-features=kern,tnum", "--output-file=" + str(o)], check=True)
    with TTFont(o) as f:      # OFL: 글자를 덜어낸 판에는 원래 이름을 못 씀
        for i in (1, 3, 4, 6, 16): f["name"].removeNames(nameID=i)
        for i in (1, 4, 6): f["name"].setName("Poster" + out.title().replace("-", ""), i, 3, 1, 0x409)
        f.save(o)
    print(out, o.stat().st_size)
