#!/usr/bin/env python3
"""情景英语 cover maker: seg2 frame + big English sentence + Chinese title line.

Usage: python3 make_cover_en.py <base_image> <english sentence> <chinese title> <out.jpg>
Style follows the 知识大赏 covers: 1080x1920, darkened frame, mustard bar,
cream bold text with heavy black stroke. English sentence sits around 38% height,
Chinese title below it in mustard.
"""
import sys, textwrap
from PIL import Image, ImageDraw, ImageFont, ImageEnhance

W, H = 1080, 1920
FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
CREAM = (247, 241, 222)
MUSTARD = (255, 196, 0)
BLACK = (0, 0, 0)

def font(size):
    return ImageFont.truetype(FONT, size, index=2)

def wrap_en(draw, text, size, max_w):
    f = font(size)
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=f) <= max_w:
            cur = t
        else:
            if cur: lines.append(cur)
            cur = w_
    if cur: lines.append(cur)
    return lines

def main():
    base_path, en, cn, out = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
    img = Image.open(base_path).convert("RGB")
    scale = max(W / img.width, H / img.height)
    img = img.resize((int(img.width * scale) + 1, int(img.height * scale) + 1))
    x = (img.width - W) // 2; y = (img.height - H) // 2
    img = img.crop((x, y, x + W, y + H))
    img = ImageEnhance.Brightness(img).enhance(0.82)
    d = ImageDraw.Draw(img)
    max_w = int(W * 0.88)
    size = 118
    while size > 56:
        lines = wrap_en(d, en, size, max_w)
        if len(lines) <= 3:
            break
        size -= 8
    f_en = font(size)
    line_h = int(size * 1.22)
    block_h = line_h * len(lines)
    top = int(H * 0.52) - block_h // 2
    for i, t in enumerate(lines):
        tw = d.textlength(t, font=f_en)
        d.text(((W - tw) / 2, top + i * line_h), t, font=f_en, fill=CREAM,
               stroke_width=max(4, size // 13), stroke_fill=BLACK)
    f_cn = font(64)
    tw = d.textlength(cn, font=f_cn)
    while tw > max_w and f_cn.size > 40:
        f_cn = font(f_cn.size - 4)
        tw = d.textlength(cn, font=f_cn)
    cn_y = top + block_h + 44
    d.text(((W - tw) / 2, cn_y), cn, font=f_cn, fill=MUSTARD,
           stroke_width=5, stroke_fill=BLACK)
    bar_w, bar_h = 150, 14
    bar_y = cn_y + int(f_cn.size * 1.55)
    d.rectangle([(W - bar_w) // 2, bar_y, (W + bar_w) // 2, bar_y + bar_h], fill=MUSTARD)
    img.save(out, quality=90)
    print(out)

if __name__ == "__main__":
    main()
