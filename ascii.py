import sys
import numpy as np
from PIL import Image, ImageFilter

RAMP = " .:-=+*#%@"
COLS, ROWS = 50, 37          # 10px Menlo cell is ~6.0 x 12 px
CROP = (80, 15, 320, 375)    # head and shoulders of the 400x400 avatar

def portrait(dense_is_bright=True):
    mask = Image.open("mask.png").convert("L").crop(CROP)
    img = Image.open("avatar.png").convert("L").crop(CROP)
    # local contrast: features (glasses, eyes, mouth) survive the downscale
    img = img.filter(ImageFilter.UnsharpMask(radius=8, percent=220, threshold=0))
    lum = np.asarray(img.resize((COLS, ROWS), Image.LANCZOS), dtype=float) / 255
    m = np.asarray(mask.resize((COLS, ROWS), Image.BOX), dtype=float) / 255
    inside = m > 0.5
    lo, hi = np.percentile(lum[inside], [2, 98])
    lum = np.clip((lum - lo) / (hi - lo), 0, 1) ** 0.8  # lift the hair out of the darkest level
    # elliptical vignette so the shoulders thin out into a bust
    y, x = np.mgrid[0:ROWS, 0:COLS]
    r = np.hypot((x - COLS / 2 + 0.5) / (COLS * 0.56), (y - ROWS * 0.40) / (ROWS * 0.64))
    fade = np.clip((1.0 - r) / 0.25, 0, 1)
    if not dense_is_bright:
        lum = 1 - lum
    keep = inside & (fade > 0.05)
    level = np.where(keep, np.maximum(1, lum * fade * (len(RAMP) - 1)), 0)
    return ["".join(RAMP[int(round(v))] for v in row).rstrip() for row in level]

if __name__ == "__main__":
    print("\n".join(portrait(sys.argv[1:] != ["light"])))
