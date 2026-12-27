"""full.png + mask.png → 앱이 쓰는 poster/bg.jpg(파랑 한 색 + 알갱이) · poster/fg.webp(덤벨만, 숫자 앞에 겹칠 것). python -I pack.py"""
from pathlib import Path
import numpy as np
from PIL import Image
H = Path(__file__).resolve().parent; O = H.parent.parent / "poster"
g = np.asarray(Image.open(H / "full.png").convert("L")).astype(float) / 255
g = np.clip(g * 1.12, 0, 1) ** .86
h = np.linspace(0, 1, g.shape[0])[:, None]
a = np.asarray(Image.open(H / "mask.png"))[..., 3]
floor = 1 - np.clip((h - .775) / .03, 0, 1) * .58 - np.clip((h - .82) / .18, 0, 1) * .2
g = g * np.where(a > 0, 1 - (1 - floor) * (1 - a / 255.), floor)          # 바닥은 글자 자리라 어둡게(덤벨은 그대로)
g = np.clip(g + np.random.default_rng(1).normal(0, .022, g.shape), 0, 1)
st = [(0, (5, 14, 38)), (.35, (9, 62, 140)), (.7, (84, 158, 236)), (1, (232, 243, 255))]
rgb = np.stack([np.interp(g, [s[0] for s in st], [s[1][k] for s in st]) for k in range(3)], -1).round().astype("uint8")
Image.fromarray(rgb).save(O / "bg.jpg", quality=82, optimize=True, progressive=True)
Image.fromarray(np.dstack([rgb, a])).save(O / "fg.webp", quality=82, method=6)
print([(p.name, p.stat().st_size) for p in O.iterdir()])
