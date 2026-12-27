"""포스터 작은 글자 글꼴을 앱에 쓰는 글자만 남겨 poster/{ko,en}-{500,700}.woff2 로. python -I design/poster/fonts.py <한글> <숫자·영문>
띄어쓰기는 한글 글꼴 것(좁은 글꼴 것은 너무 붙음). 지금 쓰는 것: pret barlow (Pretendard + Barlow Condensed, 둘 다 OFL)
한글은 index.html 에 나오는 글자 전부(운동 이름을 바꾸면 다시 돌릴 것). 원본은 design/poster/fonts/(git 제외)"""
import re, subprocess, sys
# 불꽃 포스터 큰 글자(Paperlogy 9 Black, OFL): python -I design/poster/fonts.py big
from pathlib import Path
from fontTools.ttLib import TTFont
H = Path(__file__).resolve().parent; R = H.parent.parent; BIG = sys.argv[1:] == ["big"]; ko, en = ("", "") if BIG else sys.argv[1:3]
if BIG:
    out = R / "poster/big.woff2"
    subprocess.run([sys.executable, "-m", "fontTools.subset", str(H / "fonts/Paperlogy-9Black.ttf"), "--text=" + "".join(sorted(set(re.findall(r"[가-힣]", (R / "index.html").read_text(encoding="utf-8"))))) + "0123456789 ,+%−", "--flavor=woff2", "--output-file=" + str(out)], check=True)
    with TTFont(out) as f:
        for i in (1, 3, 4, 6, 16): f["name"].removeNames(nameID=i)
        for i in (1, 4, 6): f["name"].setName("PosterBig", i, 3, 1, 0x409)
        f.save(out)
    print(out.name, out.stat().st_size); sys.exit()
han = "".join(sorted(set(re.findall(r"[가-힣]", (R / "index.html").read_text(encoding="utf-8")))))
asc = "".join(map(chr, range(33, 127))) + "–—·×"
for k, name, tx in (("ko", ko, han + " "), ("en", en, asc)):
    for w in (500, 700):
        src = next((H / "fonts").glob(f"{name}-{w}.*")); out = R / "poster" / f"{k}-{w}.woff2"
        subprocess.run([sys.executable, "-m", "fontTools.subset", str(src), "--text=" + tx, "--flavor=woff2", "--layout-features=kern,tnum", "--output-file=" + str(out)], check=True)
        with TTFont(out) as f:      # OFL: 글자를 덜어낸 판에는 원래 이름을 못 씀
            for i in (1, 3, 4, 6, 16): f["name"].removeNames(nameID=i)
            for i in (1, 4, 6): f["name"].setName("Poster%s%d" % (k.title(), w), i, 3, 1, 0x409)
            f.save(out)
        print(out.name, out.stat().st_size, end="  ")
print(len(han), "자")
