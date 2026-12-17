"""Lens-array figure for the profile README, made with my RIM code.

Input: one Lytro Illum photo from the Stanford Lytro Light Field Archive,
occlusions_25 (Raj et al., 2016), decoded ESLF with 14 x 14 pixels per lens.
  lens-array image --RIM--> 14 x 14 views --CIIR--> refocused near / far
Only the inner 8 x 8 views are used (the outer ones are vignetted). Display
only: the same exposure and gamma are applied to every panel.

    python docs/make_lens_figure.py ../ray-based-inverse-mapping occlusions_25_eslf.png docs/lens-array.webp
"""
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, sys.argv[1])          # path to ray-based-inverse-mapping
from ciir import reconstruct_views       # noqa: E402
from rim import rim                      # noqa: E402

NP = 14
NEAR, FAR = 1.0, -0.6                    # CIIR shift per view step
TW, TH, GAP = 456, 317, 14

raw = cv2.imread(sys.argv[2], cv2.IMREAD_UNCHANGED)[..., :3][..., ::-1]   # 16-bit BGR(A) -> RGB
raw = raw.astype(np.float32) / 65535.0
views = rim(raw, NP)[3:11, 3:11]                                          # (8, 8, 376, 541, 3)
near = reconstruct_views(views, NEAR)
far = reconstruct_views(views, FAR)

white = np.percentile(views[3:5, 3:5], 99.5)
def display(a):
    a = np.clip(a / white, 0, 1) ** (1 / 1.8)
    return (a * 255 + 0.5).astype(np.uint8)

M = 8                                    # CIIR edges are dark; trim them
def panel(a):
    a = display(a)[M:-M, M:-M]
    return Image.fromarray(a).resize((TW, TH), Image.LANCZOS)

# part of the lens-array image itself, at the stop sign, enlarged so each lens shows
y0, x0 = 98 * NP, 150 * NP
crop = display(raw[y0:y0 + 13 * NP, x0:x0 + 19 * NP])
p1 = Image.fromarray(crop).resize((TW, TH), Image.NEAREST)

font = ImageFont.truetype("/System/Library/Fonts/SFNS.ttf", 24)
def tag(img, text):
    img = img.convert("RGB")
    d = ImageDraw.Draw(img)
    left, top, right, bottom = d.textbbox((0, 0), text, font=font)
    w, h = right - left + 20, bottom - top + 14
    d.rectangle((12, TH - 12 - h, 12 + w, TH - 12), fill=(0, 0, 0))
    d.text((22 - left, TH - 12 - h + 7 - top), text, font=font, fill=(255, 255, 255))
    return img

canvas = Image.new("RGBA", (TW * 3 + GAP * 2, TH), (0, 0, 0, 0))
for i, (p, text) in enumerate(((p1, "Lens-array photo (part)"), (panel(near), "Focus: near"), (panel(far), "Focus: far"))):
    canvas.paste(tag(p, text), (i * (TW + GAP), 0))
canvas.save(sys.argv[3], "WEBP", quality=88, method=6)
print("views", views.shape, "->", sys.argv[3])
