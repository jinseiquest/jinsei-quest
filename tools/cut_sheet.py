#!/usr/bin/env python3
"""部屋着シート（白背景に3人：ふつう・笑顔・悲しい）を切り出して、高さ1000pxの透過webpにする。
使い方：python3 tools/cut_sheet.py <シート.png> <src/assets/chara/キャラid> [接頭辞=room] [表情,表情,…]"""
import sys
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd

src, out = sys.argv[1:3]
pre = sys.argv[3] if len(sys.argv) > 3 else 'room'
names = (sys.argv[4] if len(sys.argv) > 4 else 'normal,happy,sad').split(',')
im = Image.open(src).convert('RGB')
a = np.asarray(im).astype(int)
white = a.min(2) > 236
lab, _ = nd.label(white)
edge = np.unique(np.r_[lab[0], lab[-1], lab[:, 0], lab[:, -1]])
bg = np.isin(lab, edge[edge > 0])          # 外とつながった白だけを抜く（服の白は残す）
fl, n = nd.label(~bg)
size = nd.sum(~bg, fl, range(1, n + 1))
keep = sorted([i + 1 for i in np.argsort(size)[-len(names):]], key=lambda i: nd.center_of_mass(fl == i)[1])
for nm, i in zip(names, keep):
    m = nd.binary_fill_holes(fl == i)
    hole = m & white & ~(fl == i)
    if hole.sum() > 40:
        print('注意：囲まれた白', nm, int(hole.sum()))
    m = nd.binary_erosion(m)               # ふちの白にじみを1px落とす
    ys, xs = np.where(m)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    al = Image.fromarray((m * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(.6))
    im2 = im.copy(); im2.putalpha(al)
    im2 = im2.crop((x0, y0, x1, y1))
    im2 = im2.resize((round(im2.width * 1000 / im2.height), 1000), Image.LANCZOS)
    im2.save(f'{out}/{pre}_{nm}.webp', quality=90, method=6)
    print(nm, (int(x0), int(y0), int(x1), int(y1)), im2.size)
