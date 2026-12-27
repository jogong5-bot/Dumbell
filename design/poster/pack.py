"""full.png + mask.png → 앱이 쓰는 poster/bg.jpg(흑백 + 알갱이) · poster/fg.webp(덤벨만, 숫자 앞에 겹칠 것), close.png → poster/close.webp. python -I pack.py"""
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
g8 = (g * 255).round().astype("uint8")                                   # 흑백으로만 저장, 색은 앱이 요일마다 입힘(tint)
Image.fromarray(g8).save(O / "bg.jpg", quality=84, optimize=True, progressive=True)
Image.fromarray(np.dstack([g8, g8, g8, a])).save(O / "fg.webp", quality=82, method=6)
c = np.asarray(Image.open(H / "close.png")).astype(float) / 255               # 타오르는 포스터: 거친 흑백(어두운 데는 확 죽이고 밝은 데만 남김)
k = np.clip((c[..., :3] @ [.3, .59, .11] - .05) / .80, 0, 1); k = .04 + .92 * (.45 * k + .55 * k * k * (3 - 2 * k)) ** 1.12
k8 = (k * 255).round().astype("uint8"); Image.fromarray(np.dstack([k8, k8, k8, (c[..., 3] * 255).round().astype("uint8")])).save(O / "close.webp", quality=84, method=6)
print([(p.name, p.stat().st_size) for p in O.iterdir()])
