#!/usr/bin/env python3
"""素材の検品（docs/素材制作基準.md のサイズ基準）。
使い方:
  python3 tools/check_assets.py <フォルダ> [...]   … 取り込み前の素材を検品（下のフォルダもすべて見る）
  python3 tools/check_assets.py                     … src/assets/chara と src/assets/bg の現状を検品
基準:
  bust 512×512・icon 192×192：絵の高さ＝88%、上の余白＝12%、横は中央（許容 ±1%、横の中心は ±3%）
  bg_*.webp：720×960
"""
import os, sys
from PIL import Image

TOL, TOL_X = 1.0, 3.0


def bbox(im):
    a = im.convert('RGBA').split()[3].point(lambda v: 255 if v > 20 else 0)
    return a.getbbox()


def check(path):
    f = os.path.basename(path)
    try:
        im = Image.open(path)
    except Exception as e:
        return f'読めない（{e}）'
    w, h = im.size
    if f.startswith('bg_'):
        return None if (w, h) == (720, 960) else f'大きさ {w}×{h}（基準 720×960）'
    kind = 'bust' if f.startswith('bust_') else 'icon' if f.startswith('icon_') else None
    if not kind:
        return None
    ng = []
    sz = 512 if kind == 'bust' else 192
    if (w, h) != (sz, sz):
        ng.append(f'大きさ {w}×{h}（基準 {sz}×{sz}）')
    b = bbox(im)
    if not b:
        return '絵がない（透明）'
    hp, tp = (b[3] - b[1]) / h * 100, b[1] / h * 100
    cx = ((b[0] + b[2]) / 2) / w * 100
    if abs(hp - 88) > TOL:
        ng.append(f'高さ {hp:.0f}%（基準 88%）')
    if abs(tp - 12) > TOL:
        ng.append(f'上余白 {tp:.0f}%（基準 12%）')
    if abs(cx - 50) > TOL_X:
        ng.append(f'横の中心 {cx:.0f}%（基準 50%）')
    return '・'.join(ng) or None


def main():
    roots = sys.argv[1:] or ['src/assets/chara', 'src/assets/bg']
    n = bad = 0
    for r in roots:
        for d, _, fs in os.walk(r):
            for f in sorted(fs):
                if not f.endswith(('.webp', '.png')):
                    continue
                if not (f.startswith(('bust_', 'icon_', 'bg_'))):
                    continue
                n += 1
                p = os.path.join(d, f)
                m = check(p)
                if m:
                    bad += 1
                    print(f'NG {os.path.relpath(p)}：{m}')
    print(f'検品 {n} ファイル／基準外 {bad} ファイル')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
