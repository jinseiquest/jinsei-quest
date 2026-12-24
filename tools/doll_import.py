#!/usr/bin/env python3
"""見下ろしの家のドット絵を取り込む。使い方：python3 tools/doll_import.py <届いた素材のフォルダ>
tools/doll_guide/ の下敷きと同じ名前の画像（shell_0 / p_me / sheet_room など）を探し、
シートを1点ずつに切り分け、下敷きの位置と大きさに合わせ、1ドット＝1画素に縮めて src/assets/doll/ に置く。
そのあと src/index.html の DOLL_ART を、置いてある素材に合わせて書き直す。"""
import json, os, re, sys
from collections import deque
from statistics import median
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GUIDE = os.path.join(ROOT, 'tools/doll_guide')
OUT = os.path.join(ROOT, 'src/assets/doll')


def dots(im, w, h):
    """w×h ドットに縮める。にじみを避けるため、1ドットの中央だけを使う"""
    a = im.convert('RGBa').resize((w * 3, h * 3), Image.BOX).convert('RGBA').crop((1, 1, w * 3 - 1, h * 3 - 1))
    o = Image.new('RGBA', (w, h))
    p, q = a.load(), o.load()
    for y in range(h):
        for x in range(w):
            r, g, b, al = p[min(x * 3, a.width - 1), min(y * 3, a.height - 1)]
            q[x, y] = (r, g, b, 255) if al > 127 else (0, 0, 0, 0)
    return o


def clear(im):
    """背景が透明でない画像は、四隅とつながった同じ色を透明にする"""
    im = im.convert('RGBA')
    if im.getchannel('A').getextrema()[0] < 40:
        return im, False
    p, (w, h) = im.load(), im.size
    base = p[2, 2]
    near = lambda c: max(abs(c[i] - base[i]) for i in range(3)) < 34
    seen, todo = bytearray(w * h), deque((x, y) for x in range(w) for y in (0, h - 1))
    todo.extend((x, y) for y in range(h) for x in (0, w - 1))
    while todo:
        x, y = todo.popleft()
        if not (0 <= x < w and 0 <= y < h) or seen[y * w + x] or not near(p[x, y]):
            continue
        seen[y * w + x] = 1
        p[x, y] = (0, 0, 0, 0)
        todo.extend(((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)))
    return im, True


def bbox(im):
    return im.getchannel('A').point(lambda v: 255 if v > 127 else 0).getbbox()


def find(folder):
    r = {}
    for d, _, fs in os.walk(folder):
        for f in sorted(fs):
            n, e = os.path.splitext(f)
            if e.lower() in ('.png', '.webp'):
                r[n.lower()] = os.path.join(d, f)
    return r


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    layout = json.load(open(os.path.join(GUIDE, 'layout.json')))
    files, warn, done = find(sys.argv[1]), [], []
    os.makedirs(OUT, exist_ok=True)
    save = lambda im, n: (im.save(os.path.join(OUT, n + '.webp'), 'WEBP', lossless=True, exact=False), done.append(n))
    for n, path in files.items():
        if re.fullmatch(r'shell_[0-3]', n):
            im = Image.open(path).convert('RGBA')
            if abs(im.width / im.height - 2 / 3) > .01:
                warn.append(f'{n}: 縦横比が 2:3 ではない {im.size}')
            save(dots(im, 390, 585), n)
        elif n in ('p_me', 'p_mom', 'p_dad'):
            im, _ = clear(Image.open(path))
            c, G = im.width / 4, layout[n]
            cells = [im.crop((round(i % 4 * c), round(i // 4 * im.height / 4), round((i % 4 + 1) * c), round((i // 4 + 1) * im.height / 4))) for i in range(16)]
            B = [bbox(x) for x in cells]
            if None in B:
                warn.append(f'{n}: 空のコマがある {[i + 1 for i, b in enumerate(B) if not b]}')
                continue
            k = median(G[i][3] - G[i][1] for i in range(8)) / median(B[i][3] - B[i][1] for i in range(8))
            out = Image.new('RGBA', (256, 256))
            for i, (x, b) in enumerate(zip(cells, B)):
                if b[0] <= 1 or b[2] >= x.width - 1 or b[1] <= 1 or b[3] >= x.height - 1:
                    warn.append(f'{n}: {i + 1}コマ目が、コマの端にかかっている')
                w, h = max(1, round((b[2] - b[0]) * k)), max(1, round((b[3] - b[1]) * k))
                if h > 62 or w > 64:
                    warn.append(f'{n}: {i + 1}コマ目が大きすぎる {w}x{h}ドット')
                d = dots(x.crop(b), w, h)
                out.paste(d, (i % 4 * 64 + round((G[i][0] + G[i][2] - w) / 2), i // 4 * 64 + G[i][3] - h), d)
            save(out, n)
        elif n in layout:
            im, _ = clear(Image.open(path))
            L, sx, sy = layout[n], im.width / 1024, im.height / 1024
            for name, it in L.items():
                m = 14   # 下敷きから少しずれて描かれていても拾う
                x, y, w, h = it['px']
                cell = im.crop((round((x - m) * sx), round((y - m) * sy), round((x + w + m) * sx), round((y + h + m) * sy)))
                b = bbox(cell)
                if not b:
                    warn.append(f'{n}: {name} が見つからない')
                    continue
                g = it['box']
                gw, gh = g[2] - g[0], g[3] - g[1]
                r = ((b[2] - b[0]) / (b[3] - b[1])) / (gw / gh)
                if b[0] <= 0 or b[1] <= 0 or b[2] >= cell.width or b[3] >= cell.height:
                    warn.append(f'{n}: {name} が、決められた場所からはみ出している')
                if not .88 < r < 1.14:
                    warn.append(f'{n}: {name} の縦横比が下敷きとちがう（{r:.2f}倍）')
                    gh2 = min(it['size'][1], round(gw / ((b[2] - b[0]) / (b[3] - b[1]))))
                else:
                    gh2 = gh
                o = Image.new('RGBA', tuple(it['size']))
                d = dots(cell.crop(b), gw, gh2)
                o.paste(d, (g[0], g[3] - gh2), d)
                save(o, name)
    have = sorted(f[:-5] for f in os.listdir(OUT) if f.endswith('.webp'))
    art = {'shell': {}, 'things': {}, 'people': {}}
    for h in have:
        k = ('shell', h[6:]) if h.startswith('shell_') else ('people', h[2:]) if h.startswith('p_') else ('things', h)
        art[k[0]][k[1]] = h + '.webp'
    p = os.path.join(ROOT, 'src/index.html')
    t = open(p, encoding='utf-8').read()
    t, c = re.subn(r'const DOLL_ART=\{.*\};', lambda _: 'const DOLL_ART=' + json.dumps({**art, 'pixel': 1}, separators=(',', ':')) + ';', t)
    assert c == 1
    open(p, 'w', encoding='utf-8').write(t)
    print(f'取り込み {len(done)}点：', ' '.join(done))
    print('気になる点：' + ('なし' if not warn else ''), *warn, sep='\n  ')


if __name__ == '__main__':
    main()
