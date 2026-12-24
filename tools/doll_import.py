#!/usr/bin/env python3
"""見下ろしの家のドット絵（GBAのころの粗さ）を取り込む。使い方：python3 tools/doll_import.py <届いた素材のフォルダ>
tools/doll_guide/ の下敷きと同じ名前の画像（shell_0 / p_me / sheet_keep など）を探し、
決まったドット数（家 240×426、人物は1コマ64、小物は layout.json の大きさ）まで粗くし、色数をしぼって src/assets/doll/ に置く。
人物は、16コマの大きさ・頭の位置・足もとを下敷きにそろえ、歩くコマの頭は「立つ」コマと同じ絵にする（歩いても顔がぶれない）。
そのあと src/index.html の DOLL_ART を、置いてある素材に合わせて書き直す。"""
import json, os, re, sys
from collections import Counter, deque
from statistics import median
from PIL import Image, ImageChops

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GUIDE = os.path.join(ROOT, 'tools/doll_guide')
OUT = os.path.join(ROOT, 'src/assets/doll')
K = 4            # 1ドットを 4×4 点に分けて、いちばん多い色を選ぶ
CELL = 64


def palette(im, n):
    """不透明なところだけで n 色を選び、その色に置きかえる"""
    a = im.getchannel('A').point(lambda v: 255 if v > 127 else 0)
    # GBAと同じ各色32段階に丸める。広い面の色ばかりにならないよう、数は平方根で数える（花などの小さな色が残る）
    c = Counter(tuple(v >> 3 for v in p[:3]) for p in zip(*[iter(im.tobytes())] * 4) if p[3] > 127)
    px = [tuple(v * 255 // 31 for v in k) for k, v in c.items() for _ in range(int(v ** .5) + 1)]
    if not px:
        return im
    s = Image.new('RGB', (len(px), 1))
    s.putdata(px)
    q = s.quantize(n, Image.MEDIANCUT, kmeans=2, dither=0)
    o = im.convert('RGB').quantize(palette=q, dither=0).convert('RGBA')
    o.putalpha(a)
    return o


def dots(im, w, h, n=15):
    """w×h ドットに粗くする。平均ではなく多数決なので、にじまない。輪郭の濃い色は少し優先する"""
    a = palette(im.convert('RGBa').resize((w * K, h * K), Image.BOX).convert('RGBA'), n)
    return vote(a, w, h)


def vote(a, w, h):
    p, o = a.load(), Image.new('RGBA', (w, h))
    q = o.load()
    for y in range(h):
        for x in range(w):
            c = Counter(p[x * K + i, y * K + j] for i in range(K) for j in range(K))
            clr = sum(v for k, v in c.items() if k[3] < 128)
            if clr * 2 > K * K:
                continue
            c = {k: v * (1.5 if sum(k[:3]) < 210 else 1) for k, v in c.items() if k[3] > 127}
            q[x, y] = max(c, key=c.get)
    return o


def snap(im, n):
    """人物のコマを1つずつ粗くする。升目の切り方を 4×4 通りためし、元の絵にいちばん近いものを使う（目や口がつぶれにくい）"""
    a, S = palette(im.convert('RGBa').convert('RGBA'), n), CELL * K
    o = Image.new('RGBA', (CELL * 4, CELL * 4))
    for i in range(16):
        x, y = i % 4 * S, i // 4 * S
        c = a.crop((x, y, x + S, y + S))
        best = None
        cb = bbox(c)
        mx, y1 = (cb[0] + cb[2]) // 2, cb[1] + (cb[3] - cb[1]) * 2 // 5
        face = (mx - 8 * K, y1 - 6 * K, mx + 8 * K, y1 + 6 * K)   # 目と口のあたりは重く見る
        for dx in range(K):
            for dy in range(K):
                m = Image.new('RGBA', (S, S))
                m.paste(c, (dx - 1, dy - 1))
                d = vote(m, CELL, CELL)
                e = ImageChops.difference(d.resize((S, S), Image.NEAREST).convert('RGBa'), m.convert('RGBa'))
                e = sum(v * k * n for z, n in ((e, 1), (e.crop(face), 4)) for b in z.split() for v, k in enumerate(b.histogram()))
                if best is None or e < best[0]:
                    best = (e, d)
        d, b = best[1], bbox(best[1])
        foot = round(bbox(c)[3] / K)
        o.paste(d.crop((0, b[1], CELL, b[3])), (i % 4 * CELL, i // 4 * CELL + foot - (b[3] - b[1])))
    return o


def exact(im, f):
    """升目のそろった小物を、f×f 点ごとの多数決でそのまま読む"""
    w, h = round(im.width / f), round(im.height / f)
    p, o, al = im.load(), Image.new('RGBA', (w, h)), Counter(zip(*[iter(im.tobytes())] * 4))
    for y in range(h):
        for x in range(w):
            c = Counter(p[u, v] if p[u, v][3] > 127 else (0, 0, 0, 0) for u in range(x * f, min(im.width, x * f + f)) for v in range(y * f, min(im.height, y * f + f)))
            o.putpixel((x, y), max(c, key=lambda v: (c[v], sum(v[:3]) > 210, al[v])))   # 同数なら、輪郭より中の色、さらに絵の中で多いほうの色
    return o


def clear(im):
    """背景が透明でない画像は、四隅とつながった同じ色を透明にする"""
    im = im.convert('RGBA')
    if im.getchannel('A').getextrema()[0] < 40:
        return im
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
    return im


def bbox(im):
    return im.getchannel('A').point(lambda v: 255 if v > 127 else 0).getbbox()


def head(im, b):
    """頭の [左, 右]：上から4割のうち、幅の広い行の中央値（両手を上げたコマでも大きくずれない）"""
    a, h = im.getchannel('A').load(), b[3] - b[1]
    r = []
    for y in range(b[1] + h // 8, b[1] + max(h // 8 + 1, h * 2 // 5)):
        xs = [x for x in range(b[0], b[2]) if a[x, y] > 127]
        if xs:
            r.append((xs[0], xs[-1] + 1))
    return median(x[0] for x in r), median(x[1] for x in r)


def split(im, c, r):
    """横c×縦rのマスに分ける。線で切らず、つながったかたまりごとに、中心が入るマスへ入れる（少しはみ出しても欠けない）。余白は切り落とす"""
    W, H = 512, max(1, round(512 * im.height / im.width))
    a = im.getchannel('A').resize((W, H), Image.BOX).point(lambda v: 255 if v > 60 else 0)
    p, seen, parts = a.load(), bytearray(W * H), []
    for sy in range(H):
        for sx in range(W):
            if seen[sy * W + sx] or not p[sx, sy]:
                continue
            q, S = [(sx, sy)], []
            seen[sy * W + sx] = 1
            while q:
                x, y = q.pop()
                S.append((x, y))
                for u in (x - 1, x, x + 1):
                    for v in (y - 1, y, y + 1):
                        if 0 <= u < W and 0 <= v < H and p[u, v] and not seen[v * W + u]:
                            seen[v * W + u] = 1
                            q.append((u, v))
            if len(S) > 5:
                parts.append(S)
    M = [Image.new('L', (W, H)) for _ in range(c * r)]
    big = [0] * (c * r)
    for S in parts:
        X, Y = [s[0] for s in S], [s[1] for s in S]
        x, y = (min(X) + max(X)) / 2, (min(Y) + max(Y)) / 2
        i = min(c - 1, int(x * c / W)) + min(r - 1, int(y * r / H)) * c
        big[i] = max(big[i], max(X) - min(X), max(Y) - min(Y))
        m = M[i].load()
        for s in S:
            for u in (-1, 0, 1):
                for v in (-1, 0, 1):
                    if 0 <= s[0] + u < W and 0 <= s[1] + v < H:
                        m[s[0] + u, s[1] + v] = 255
    out = []
    for i in range(c * r):
        m = M[i].resize(im.size, Image.NEAREST)
        e = Image.new('RGBA', im.size)
        e.paste(im, (0, 0), ImageChops.darker(m, im.getchannel('A')))
        b, w, h = bbox(e), im.width / c, im.height / r
        if b is None:
            out.append(None)
            continue
        if b[2] - b[0] > w * 1.25 or b[3] - b[1] > h * 1.25:
            out.append('つながっている')
            continue
        out.append(e.crop(b))
    return out


def dehalo(o):
    """白い背景を消したあとに残る、輪郭の外側の明るいふちを落とす"""
    p, (w, h) = o.load(), o.size
    A = lambda x, y: 0 <= x < w and 0 <= y < h and p[x, y][3] > 0
    N = ((1, 0), (-1, 0), (0, 1), (0, -1))
    drop = [(x, y) for y in range(h) for x in range(w) if p[x, y][3] and sum(p[x, y][:3]) > 330
            and any(not A(x + a, y + b) and A(x - a, y - b) and sum(p[x - a, y - b][:3]) < 270 for a, b in N)]
    for v in drop:
        p[v] = (0, 0, 0, 0)
    for _ in range(2):   # 外へ1つだけ飛び出した、明るい点
        for x, y in [(x, y) for y in range(h) for x in range(w) if p[x, y][3] and sum(p[x, y][:3]) > 330 and sum(A(x + a, y + b) for a, b in N) < 2]:
            p[x, y] = (0, 0, 0, 0)
    return o


def native(im, w, h):
    """ドットの升目がそろっている絵なら、1ドット＝1画素にして返す（作り直さないので、1ドットも崩れない）"""
    if im.width % w or im.height % h or im.width // w != im.height // h or im.width == w:
        return None
    s = im.convert('RGB').resize((w, h), Image.BOX)
    d = ImageChops.difference(im.convert('RGB'), s.resize(im.size, Image.NEAREST)).convert('L')
    return s if sum(d.histogram()[12:]) < im.width * im.height * .004 else None


def legs(o, a, w, hip, left):
    """歩くコマの足を、立つコマの足から作る（白い靴が背景と区別できず、欠けて届いたとき用）。left＝左の足を上げる"""
    cut = lambda i, b: o.crop((i % 4 * CELL + b[0], i // 4 * CELL + b[1], i % 4 * CELL + b[2], i // 4 * CELL + b[3]))
    s, r = cut(a, (0, hip, CELL, CELL)), Image.new('RGBA', (CELL, CELL - hip))
    b = bbox(s)
    m = (b[0] + b[2]) // 2
    up, dn = ((0, m), (m, CELL)) if left else ((m, CELL), (0, m))
    for (x0, x1), dy in ((up, 3), (dn, 0)):
        r.paste(s.crop((x0, dy, x1, CELL - hip)), (x0, 0))
    o.paste(r, (w % 4 * CELL, w // 4 * CELL + hip))


def people(n, path, L, warn):
    C = CELL * 4
    raw = Image.open(path)
    nat = native(raw, C, C)
    src = dehalo(palette(clear(nat), 22)) if nat else clear(raw)
    cells = split(src, 4, 4)
    g0 = clear(Image.open(os.path.join(GUIDE, n + '.png')).resize((C, C), Image.NEAREST))
    G = [g0.crop((i % 4 * CELL, i // 4 * CELL, (i % 4 + 1) * CELL, (i // 4 + 1) * CELL)) for i in range(16)]
    g = [bbox(x) for x in G]
    bad = [i + 1 for i, x in enumerate(cells) if not isinstance(x, Image.Image)]
    if bad:
        warn.append(f'{n}: 空か、となりとつながっているコマがあるので、取り込まなかった {bad}')
        return None
    B = [(0, 0) + x.size for x in cells]
    std = [0, 1, 2, 4, 5, 6]
    k = median(g[i][3] - g[i][1] for i in std) / median(B[i][3] - B[i][1] for i in std)
    q = 1 if nat else K
    if nat and .88 < k < 1.14:
        k = 1
    sheet = Image.new('RGBA', (C * q, C * q))
    for i, (x, b) in enumerate(zip(cells, B)):
        want = (g[i][3] - g[i][1]) / ((b[3] - b[1]) * k)
        if not .85 < want < 1.18:
            warn.append(f'{n}: {i + 1}コマ目の高さが下敷きとちがう（{1 / want:.2f}倍）')
        # コマごとの大きさのゆれを消す。大きくちがうときは姿勢のちがいとみて、全体の倍率のまま使う
        z = k if nat else k * want if .85 < want < 1.18 else k
        s = x if z * q == 1 else x.convert('RGBa').resize((round(x.width * z * q), round(x.height * z * q)), Image.LANCZOS if z * q > 1 else Image.BOX).convert('RGBA')
        hx, gx = head(x, b), head(G[i], g[i])
        px = round(((gx[0] + gx[1]) / 2 - (hx[0] + hx[1]) / 2 * z) * q)
        cell = Image.new('RGBA', (CELL * q, CELL * q))
        cell.paste(s, (px, g[i][3] * q - s.height), s)
        sheet.paste(cell, (i % 4 * CELL * q, i // 4 * CELL * q))
    o = sheet if nat else dehalo(snap(sheet, 22))
    neck = L['neck']
    for i, x0, x1, y in L.get('mouth', ()):   # つぶれた口の両はしに、同じ色のドットを1つ上に足す（元の絵のほほえみに戻す）
        x, y = i % 4 * CELL, i // 4 * CELL + y
        for u in (x0 - 1, x1 + 1):
            o.putpixel((x + u, y - 1), o.getpixel((x + x0, y)))
    if not nat:   # 同じ向きの顔は、立つコマの顔にそろえる（姿勢が変わっても表情がぶれない）
        for a, ws in ((0, (8, 9, 12, 13)), (4, (10, 11, 14, 15))):
            box = lambda i: (i % 4 * CELL, i // 4 * CELL, i % 4 * CELL + CELL, i // 4 * CELL + CELL)
            A = o.crop(box(a))
            t0 = bbox(A)[1]
            hd = A.crop((0, t0, CELL, neck))
            for w in ws:
                X = o.crop(box(w))
                t = bbox(X)[1]
                ha, hx = head(A, bbox(A)), head(X.crop((0, 0, CELL, t + neck - t0)), (0, t, CELL, t + neck - t0))
                dx = round((hx[0] + hx[1] - ha[0] - ha[1]) / 2)
                X.paste(Image.new('RGBA', (CELL, t + neck - t0)), (0, 0))
                X.paste(hd, (dx, t))
                o.paste(X, box(w))
    for a, ws in ((0, (1, 2)), (4, (5, 6))):   # 歩くコマの頭は、立つコマの頭をそのまま使う
        for w in ws:
            y = a // 4 * CELL
            o.paste(o.crop((a % 4 * CELL, y, (a % 4 + 1) * CELL, y + neck)), (w % 4 * CELL, y))
            if L.get('hip'):
                legs(o, a, w, L['hip'][a // 4], w == ws[0])
    return o


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    layout = json.load(open(os.path.join(GUIDE, 'layout.json')))
    files, warn, done = {}, [], []
    for d, _, fs in os.walk(sys.argv[1]):
        for f in sorted(fs):
            n, e = os.path.splitext(f)
            if e.lower() in ('.png', '.webp'):
                files[n.lower()] = os.path.join(d, f)
    os.makedirs(OUT, exist_ok=True)
    save = lambda im, n: (im.save(os.path.join(OUT, n + '.webp'), 'WEBP', lossless=True, exact=False), done.append(n))
    for n, path in files.items():
        if re.fullmatch(r'shell_([0-3]|night)', n):
            im = Image.open(path).convert('RGBA')
            if abs(im.width / im.height - 240 / 426) > .012:
                warn.append(f'{n}: 縦横比が 9:16 ではない {im.size}（位置合わせがずれる）')
            save(dots(im, 240, 426, 64).convert('RGB'), n)
        elif n in ('p_me', 'p_mom', 'p_dad'):
            o = people(n, path, layout[n], warn)
            if o:
                save(o, n)
        elif n in layout:
            L, im = layout[n], clear(Image.open(path))
            c, r = L['grid']
            cells = split(im, c, r)
            for cell, (name, (w, h)) in zip(cells, L['items']):
                if not isinstance(cell, Image.Image):
                    warn.append(f'{n}: {name} が見つからないか、となりとつながっている')
                    continue
                b = bbox(cell)
                q = min(w / (b[2] - b[0]), h / (b[3] - b[1]))
                w2, h2 = max(1, round((b[2] - b[0]) * q)), max(1, round((b[3] - b[1]) * q))
                if w2 < w * .8 or h2 < h * .8:
                    warn.append(f'{n}: {name} の縦横比が下敷きとちがう（{w2}×{h2}、下敷きは {w}×{h}）')
                if name in L.get('hole', ()):   # 輪の内側に残った背景の白も抜く
                    cell.putdata([(0, 0, 0, 0) if min(v[:3]) > 244 else v for v in zip(*[iter(cell.tobytes())] * 4)])
                f = max(1, round((b[2] - b[0]) / w))
                fit = native(Image.open(path), *(v // 4 for v in im.size)) and f % 4 == 0
                d = palette(exact(cell.crop(b), f), 15) if fit else dehalo(dots(cell.crop(b), w2, h2))
                w2, h2 = d.size
                if L.get('wall'):
                    for x, y in ((0, 0), (w2 - 1, 0), (0, h2 - 1), (w2 - 1, h2 - 1)):   # 額の角だけ色がちがって見えるのを防ぐ
                        d.putpixel((x, y), d.getpixel((min(max(x, 1), w2 - 2), y)))   # 奥の壁は右へ行くほど下がるので、右半分を1ドット下げる
                    o = Image.new('RGBA', (w2, h2 + 1))
                    o.paste(d.crop((0, 0, w2 // 2, h2)), (0, 0))
                    o.paste(d.crop((w2 // 2, 0, w2, h2)), (w2 // 2, 1))
                    d = o
                save(d, name)
    art = {'shell': {}, 'people': {}, 'things': {}}
    for h in sorted(f[:-5] for f in os.listdir(OUT) if f.endswith('.webp')):
        k = ('shell', h[6:]) if h.startswith('shell_') else ('people', h[2:]) if h.startswith('p_') else ('things', h)
        art[k[0]][k[1]] = h + '.webp'
    p = os.path.join(ROOT, 'src/index.html')
    t = open(p, encoding='utf-8').read()
    t, c = re.subn(r'const DOLL_ART=\{.*\};', lambda _: 'const DOLL_ART=' + json.dumps(art, separators=(',', ':')) + ';', t)
    assert c == 1
    open(p, 'w', encoding='utf-8').write(t)
    print(f'取り込み {len(done)}点：', ' '.join(done))
    print('気になる点：' + ('なし' if not warn else ''), *warn, sep='\n  ')


if __name__ == '__main__':
    main()
