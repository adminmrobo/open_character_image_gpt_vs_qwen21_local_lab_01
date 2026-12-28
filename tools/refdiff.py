"""전신 ref에서 두 모델이 서로 다른 부분(하의와 신발)을 청록색으로 표시한 그림을 만든다. 원본 ref는 바꾸지 않는다."""
import os, numpy as np
from PIL import Image, ImageDraw
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T = (0, 128, 112)
for c in ("haru", "sia", "moa", "teacher"):
    for n, f in (("gpt", f"refs/gpt/{c}_body_front.webp"), ("local", f"refs/qwen21/{c}_body_shorts.webp")):
        m = Image.open(os.path.join(R, f)).convert("RGB"); a = np.asarray(m).astype(int); h, w = a.shape[:2]
        mid = a[:, int(w * .4):int(w * .6)]; dark = ((mid.max(2) < 105) & (mid.max(2) - mid.min(2) < 25)).mean(1)   # 몸 가운데의 짙은 회색 바지
        y = next(i for i in range(int(h * .36), int(h * .6)) if dark[i:i + 12].min() > .8) - 4
        ink = np.where((a.min(2) < 225)[y:int(h * .97)].any(0))[0]; x0, x1 = max(5, ink.min() - 8), min(w - 6, ink.max() + 8)
        o = m.convert("RGBA"); v = Image.new("RGBA", o.size, (0, 0, 0, 0)); ImageDraw.Draw(v).rounded_rectangle((x0, y, x1, h - 5), 16, fill=T + (46,), outline=T + (255,), width=7)
        Image.alpha_composite(o, v).convert("RGB").save(os.path.join(R, f"assets/refdiff/{c}_{n}.webp"), "WEBP", quality=92); print(c, n, y, x0, x1, (w, h))
