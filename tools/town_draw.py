#!/usr/bin/env python3
"""【参考の控え】最初のB案の試作：近所一帯の1枚絵。2026-12-24 から、街はゲームの中のプログラムで描く（src/index.html の「近所の街」）。使い方：python3 tools/town_draw.py
tools/town_guide/plan_b/town_0.webp（416×416ドット）と、map.json（通り道・立ち位置・手前に重なる物）を書き出す。
別の絵に替えるときは、town_0.webp を差し替え、map.json の座標を新しい絵に合わせる。ゲームの中身は変えなくてよい。
地面の座標 (u,v)：u は画面の右下へ、v は左下へのびる。高さ z。画面へは P() で写す。"""
import json, os, random
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'tools/town_guide/plan_b')
W = H = 416
P = lambda u, v, z=0: (208 + u - v, (u + v) / 2 - z)
im = Image.new('RGB', (W, H), '#86C45A')
d = ImageDraw.Draw(im)
R = random.Random(7)
INK = '#3A2218'
OCC = []


def rgb(c):
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) if isinstance(c, str) else c


def mix(a, b, t):
    a, b = rgb(a), rgb(b)
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3))


def poly(L, c, o=None):
    L = [(round(x), round(y)) for x, y in L]
    d.polygon(L, fill=c)
    if o:
        d.line(L + L[:1], fill=o)


def ground(u0, v0, u1, v1, c, o=None):
    poly([P(u0, v0), P(u1, v0), P(u1, v1), P(u0, v1)], c, o)


def hull(L):
    L = sorted(set((round(x), round(y)) for x, y in L))
    def half(L):
        h = []
        for p in L:
            while len(h) > 1 and (h[-1][0] - h[-2][0]) * (p[1] - h[-2][1]) - (h[-1][1] - h[-2][1]) * (p[0] - h[-2][0]) <= 0:
                h.pop()
            h.append(p)
        return h
    return half(L)[:-1] + half(L[::-1])[:-1]


def occ(base, pts):
    """base：足もとの線（左から右）。人の足がこの線より上（奥）なら、pts の形が人の手前に来る"""
    OCC.append({'b': [[round(x), round(y)] for x, y in base], 'p': [list(p) for p in hull(pts)]})


def box(u0, v0, u1, v1, z0, z1, top, front=None, side=None, o=INK, hide=True):
    """箱。front＝左下を向く面、side＝右下を向く面"""
    front, side = front or mix(top, '#5A3A3A', .18), side or mix(top, '#3A2A4A', .34)
    F = [P(u0, v1, z0), P(u1, v1, z0), P(u1, v1, z1), P(u0, v1, z1)]
    S = [P(u1, v1, z0), P(u1, v0, z0), P(u1, v0, z1), P(u1, v1, z1)]
    T = [P(u0, v0, z1), P(u1, v0, z1), P(u1, v1, z1), P(u0, v1, z1)]
    poly(F, front, o), poly(S, side, o), poly(T, top, o)
    if hide:
        occ([P(u0, v1), P(u1, v1), P(u1, v0)], F + S + T)


def onfront(v, u0, u1, z0, z1, c, o=None):
    poly([P(u0, v, z0), P(u1, v, z0), P(u1, v, z1), P(u0, v, z1)], c, o)


def onside(u, v0, v1, z0, z1, c, o=None):
    poly([P(u, v1, z0), P(u, v0, z0), P(u, v0, z1), P(u, v1, z1)], c, o)


def shade(u0, v0, u1, v1):
    """右下へ落ちる影"""
    m = Image.new('L', (W, H))
    ImageDraw.Draw(m).polygon([P(u0, v0), P(u1, v0), P(u1, v1), P(u0, v1)], fill=255)
    im.paste(Image.eval(im, lambda v: v * 4 // 5), (0, 0), m)


def tree(u, v, r=11, h=12, c='#5FAE45', fruit=None):
    x, y = map(round, P(u, v))
    e = [x - r + 1, y - r // 3, x + r + 3, y + r // 3]
    m = Image.new('L', (W, H)); ImageDraw.Draw(m).ellipse(e, fill=255)
    im.paste(Image.eval(im, lambda q: q * 4 // 5), (0, 0), m)
    d.rectangle([x - 2, y - h, x + 1, y], fill='#8A5A34', outline=INK)
    dk, lt, ol = mix(c, '#1F5A3A', .45), mix(c, '#E8F58A', .45), mix(c, '#12382A', .8)
    B = [(0, -h - r * 1.0, r), (-r * .6, -h - r * .5, r * .66), (r * .6, -h - r * .45, r * .66)]
    for g, col in ((1, ol), (0, dk)):
        for a, b, q in B:
            d.ellipse([x + a - q - g, y + b - q - g, x + a + q + g, y + b + q + g], fill=col)
    for a, b, q in B:
        d.ellipse([x + a - q, y + b - q, x + a + q - 2, y + b + q - 4], fill=c)
    for a, b, q in B:
        for _ in range(int(q * 1.6)):
            X, Y = x + a + R.uniform(-q * .7, q * .2), y + b + R.uniform(-q * .8, 0)
            d.line([X, Y, X + 1, Y], fill=lt)
        for _ in range(int(q)):
            X, Y = x + a + R.uniform(-q * .5, q * .7), y + b + R.uniform(0, q * .6)
            d.line([X, Y, X + 1, Y], fill=fruit or dk)
    occ([(x - 3, y), (x + 3, y)], [(x + a + s * (q + 1), y + b + t * (q + 1)) for a, b, q in B for s, t in ((-1, -.4), (-1, .4), (1, -.4), (1, .4), (-.4, -1), (.4, -1), (-.4, 1), (.4, 1))])
    occ([(x - 3, y), (x + 3, y)], [(x - 2, y - h), (x + 2, y - h), (x + 2, y), (x - 2, y)])


def bush(u, v, r=5, c='#5FAE45', fl=None):
    x, y = map(round, P(u, v))
    d.ellipse([x - r - 1, y - r - 2, x + r + 1, y + 2], fill=mix(c, '#12382A', .8))
    d.ellipse([x - r, y - r - 1, x + r, y + 1], fill=mix(c, '#1F5A3A', .35))
    d.ellipse([x - r, y - r - 1, x + r - 2, y - 1], fill=c)
    for _ in range(r):
        X, Y = x + R.randint(-r + 2, r - 3), y - R.randint(1, r)
        d.rectangle([X, Y, X + 1, Y + (1 if fl else 0)], fill=fl or mix(c, '#E8F58A', .5))


def hedge(u0, v0, u1, v1, z=8, c='#6DB84C'):
    box(u0, v0, u1, v1, 0, z, c, mix(c, '#1F5A3A', .4), mix(c, '#1F5A3A', .6), mix(c, '#12382A', .8))
    for _ in range(int((u1 - u0) + (v1 - v0)) // 2):
        x, y = P(R.uniform(u0, u1), R.uniform(v0, v1), z)
        d.line([x, y, x + 1, y], fill=mix(c, '#E8F58A', .5))


def house(u0, v0, u1, v1, h=26, roof='#5F7FB8', wall='#F6E3BE', rise=20, door=None):
    """屋根のある、よその家。棟は u の向き"""
    shade(u1, v0 + 4, u1 + 12, v1)
    m, e = (v0 + v1) / 2, 5
    side = mix(wall, '#6A5A7A', .3)
    F = [P(u0, v1), P(u1, v1), P(u1, v1, h), P(u0, v1, h)]
    G = [P(u1, v1), P(u1, v0), P(u1, v0, h), P(u1, m, h + rise), P(u1, v1, h)]
    poly(F, wall, INK), poly(G, side, INK)
    onside(u1, m - 7, m + 7, h - 12, h - 1, '#9CCBE8', INK); onside(u1, m - .5, m + .5, h - 12, h - 1, INK)
    k = door if door is not None else (u0 + u1) / 2 - 5
    onfront(v1, k, k + 10, 0, 18, '#9A6238', INK)
    d.point(P(k + 8, v1, 8), fill='#F8D848')
    for a in (u0 + 5, u1 - 17):
        if a + 12 < k - 1 or a > k + 11:
            onfront(v1, a, a + 12, 8, 18, '#9CCBE8', INK); onfront(v1, a + 5.5, a + 6.5, 8, 18, INK); onfront(v1, a + 1, a + 4, 14, 17, '#E4F4FC')
    q = e * rise / (m - v0)
    A = [P(u0 - e, m, h + rise), P(u1 + e, m, h + rise), P(u1 + e, v1 + e, h - q), P(u0 - e, v1 + e, h - q)]
    B = [P(u0 - e, m, h + rise), P(u1 + e, m, h + rise), P(u1 + e, v0 - e, h - q), P(u0 - e, v0 - e, h - q)]
    poly(B, mix(roof, '#1A1A3A', .3), INK), poly(A, roof, INK)
    for i in range(1, 6):
        t = i / 6
        a, b = [tuple(A[0][j] + (A[3][j] - A[0][j]) * t for j in (0, 1)), tuple(A[1][j] + (A[2][j] - A[1][j]) * t for j in (0, 1))]
        d.line([a[0] + 1, a[1], b[0] - 1, b[1]], fill=mix(roof, '#1A1A3A', .28))
    d.line([P(u0 - e, m, h + rise), P(u1 + e, m, h + rise)], fill=mix(roof, '#FFFFFF', .55))
    occ([P(u0, v1), P(u1, v1), P(u1, v0)], F + G + A + B)


def pole(u, v, h=62):
    x, y = map(round, P(u, v))
    d.rectangle([x - 1, y - h, x + 1, y], fill='#9A948C', outline=INK)
    d.line([x - 8, y - h + 5, x + 8, y - h + 9], fill=INK, width=2)
    occ([(x - 2, y), (x + 2, y)], [(x - 1, y - h), (x + 1, y - h), (x + 1, y), (x - 1, y)])


# ---- 地面 ----
for _ in range(1500):
    x, y = R.randrange(W), R.randrange(H)
    c = R.choice(('#76B64E', '#97D168', '#76B64E'))
    d.line([x, y, x + 1, y], fill=c)
ROAD, WALK, KERB = '#B9B6BE', '#E9DFC8', '#A79C8C'
for a in ((-300, 254, 700, 296), (182, -300, 224, 700)):
    ground(*a, KERB); ground(a[0] + 1, a[1] + 1, a[2] - 1, a[3] - 1, WALK)
for a in ((-300, 263, 700, 287), (191, -300, 215, 700)):
    ground(*a, KERB); ground(a[0] + 1, a[1] + 1, a[2] - 1, a[3] - 1, ROAD)
ground(192, 264, 214, 286, ROAD)
for i in range(-300, 700, 14):   # 歩道の目地
    for v0, v1 in ((255, 262), (288, 295)):
        if not 182 < i < 224:
            d.line([P(i, v0), P(i, v1)], fill='#D3C7AC')
    for u0, u1 in ((183, 190), (216, 223)):
        if not 254 < i < 296:
            d.line([P(u0, i), P(u1, i)], fill='#D3C7AC')
for i in range(-296, 700, 20):   # 中央線
    if not 176 < i < 226:
        ground(i, 274.5, i + 9, 276, '#F4F0E4')
    if not 246 < i < 300:
        ground(202.5, i, 204, i + 9, '#F4F0E4')
for i in range(5):               # 横断歩道
    ground(182, 265 + i * 4.6, 190, 267 + i * 4.6, '#F8F5EA')
    ground(216, 265 + i * 4.6, 224, 267 + i * 4.6, '#F8F5EA')

class later:
    """ためておいて、奥から順に描く"""
    Q = []

    def __init__(self, f, key):
        self.f, self.key = f, key

    def __call__(self, *a, **k):
        later.Q.append((self.key(*a), self.f, a, k))


def flush():
    for _, f, a, k in sorted(later.Q, key=lambda q: q[0]):
        f(*a, **k)
    later.Q = []


mid = lambda u0, v0, u1, v1, *a: (u0 + u1 + v0 + v1) / 2
_tree, _bush, _hedge, _house = tree, bush, hedge, house
tree, bush = later(tree, lambda u, v, *a: u + v), later(bush, lambda u, v, *a: u + v)
hedge, house = later(hedge, mid), later(house, mid)


def flat(u0, v0, u1, v1, h, wall, roof, floors=1, sign=None, clock=False):
    """四角い建物（学校・店）"""
    shade(u1, v0 + 4, u1 + 12, v1)
    box(u0, v0, u1, v1, 0, h, roof, wall, mix(wall, '#6A5A7A', .3))
    box(u0 + 2, v0 + 2, u1 - 2, v1 - 2, h - 2, h - 2, mix(roof, '#3A2A4A', .15), hide=False)
    for f in range(floors):
        z = 7 + f * 15
        for k in range(int(u0) + 5, int(u1) - 9, 11):
            onfront(v1, k, k + 8, z, z + 8, '#9CCBE8', INK); onfront(v1, k + 1, k + 3, z + 4, z + 7, '#E4F4FC')
        for k in range(int(v0) + 5, int(v1) - 9, 11):
            onside(u1, k, k + 8, z, z + 8, '#7FB4D4', INK)
    if clock:
        c = (u0 + u1) / 2
        box(c - 9, v1 - 8, c + 9, v1 + 2, 0, h + 12, roof, wall, mix(wall, '#6A5A7A', .3))
        onfront(v1 + 2, c - 5, c + 5, 0, 13, '#7A5A48', INK); onfront(v1 + 2, c - .5, c + .5, 0, 13, INK)
        x, y = map(round, P(c, v1 + 2, h + 4)); d.ellipse([x - 4, y - 4, x + 4, y + 4], fill='#FFFFFF', outline=INK); d.line([x, y - 2, x, y, x + 2, y], fill=INK)


def shop(u0, v0, u1, v1, h=26):
    """道（右下）に向いた店。日よけつき"""
    shade(u1, v0 + 4, u1 + 6, v1)
    box(u0, v0, u1, v1, 0, h, '#C98A5A', '#F6E3BE', '#EBD2A8')
    box(u0 + 2, v0 + 2, u1 - 2, v1 - 2, h - 2, h - 2, '#B07848', hide=False)
    onside(u1, v0 + 4, v1 - 18, 5, 15, '#BFE4F2', INK); onside(u1, v1 - 14, v1 - 5, 0, 16, '#8A5A34', INK); onside(u1, v1 - 12, v1 - 7, 7, 14, '#BFE4F2')
    for i, k in enumerate(range(int(v0) + 7, int(v1) - 20, 5)):          # 棚の品物
        onside(u1, k, k + 3, 6, 9, ('#E8A84A', '#D9804A', '#F2C86A')[i % 3], INK)
    n = 8
    for i in range(n):                                              # しましまの日よけ
        a, b = v0 + 1 + (v1 - v0 - 2) * i / n, v0 + 1 + (v1 - v0 - 2) * (i + 1) / n
        poly([P(u1, a, 21), P(u1, b, 21), P(u1 + 8, b, 15), P(u1 + 8, a, 15)], '#E0594B' if i % 2 else '#FFF6E4')
    L = [P(u1, v0 + 1, 21), P(u1, v1 - 1, 21), P(u1 + 8, v1 - 1, 15), P(u1 + 8, v0 + 1, 15)]; d.line(L + L[:1], fill=INK)
    occ([P(u1, v1), P(u1 + 8, v1), P(u1 + 8, v0)], [P(u1, v0 + 1, 21), P(u1, v1 - 1, 21), P(u1 + 8, v1 - 1, 15), P(u1 + 8, v0 + 1, 15)])
    box(u1 - 3, v0 + 8, u1 + 1, v1 - 8, h - 2, h + 9, '#7A4A2A', '#7A4A2A', '#FFF3D0', hide=False)
    for k in (0, 6, 12, 18):                                        # 看板の字のかわりの、丸いパンの絵
        x, y = map(round, P(u1 + 1, v0 + 16 + k, h + 3)); d.ellipse([x - 2, y - 2, x + 1, y + 1], fill='#D9904A', outline='#9A5A2A')


flat_, shop_ = later(flat, mid), later(shop, mid)

# ---- 奥の家なみ ----
ground(92, 34, 180, 92, '#E6D3A0', '#B79C68')      # 校庭
for _ in range(60):
    x, y = P(R.uniform(94, 178), R.uniform(38, 90)); d.line([x, y, x + 1, y], fill=R.choice(('#D8C088', '#F2E4BC')))
d.ellipse([P(136, 66)[0] - 30, P(136, 66)[1] - 12, P(136, 66)[0] + 30, P(136, 66)[1] + 12], outline='#FBF4DE')
flat_(100, -4, 176, 32, 36, '#F7EBD2', '#8FA3B8', 2, clock=True)
for a in ((-10, -30, 40, 16, '#C9604E', '#F6E3BE'), (236, -50, 292, 0, '#5E9A7A', '#F6E3BE'), (312, -50, 372, 0, '#C98A3E', '#F3EAD6'), (22, 34, 80, 84, '#5F7FB8', '#F3EAD6'), (236, 24, 294, 72, '#C9604E', '#F6E3BE'), (314, 24, 374, 72, '#5F7FB8', '#F3EAD6')):
    house(*a[:4], roof=a[4], wall=a[5])
for u, v in ((62, 6), (84, -10), (88, 40), (88, 64), (178, 6), (228, 14), (302, 34), (304, 60), (384, 40), (14, 90)):
    tree(u, v, 9, 9, R.choice(('#5FAE45', '#74B848')), '#F6B4CC' if v in (40, 64) else None)
hedge(92, 94, 168, 98); hedge(230, 82, 380, 86); hedge(178, 34, 181, 60, 6)
house(16, 104, 72, 148, roof='#C98A3E')
ground(92, 104, 178, 148, '#A5D672')
for u, v in ((100, 112), (122, 110), (146, 112), (170, 114), (170, 136)):
    tree(u, v, 9, 9, '#74B848' if u % 4 else '#5FAE45')
house(4, 176, 60, 226, roof='#8A6FA8', wall='#F3EAD6'); hedge(0, 244, 66, 248); tree(66, 236, 8, 8); tree(66, 168, 8, 8)
flush()

# ---- 実家（屋根なし） ----
U0, V0, U1, V1, HH = 84, 158, 172, 226, 32
ground(78, 150, 180, 254, '#A5D672', '#6FA94C')
shade(U1, V0 + 6, U1 + 8, V1)
box(U0 - 3, V0 - 3, U1 + 1, V1 + 1, -1, 2, '#D9A05A', '#A8703E', '#8A5834', hide=False)
FL = [P(U0, V0, 2), P(U1, V0, 2), P(U1, V1, 2), P(U0, V1, 2)]
poly(FL, '#E2A860', INK)
for i in range(V0 + 5, V1, 5):
    d.line([P(U0 + 1, i, 2), P(U1 - 1, i, 2)], fill='#CE9250')
ground2 = lambda u0, v0, u1, v1, c, o=None: poly([P(u0, v0, 2), P(u1, v0, 2), P(u1, v1, 2), P(u0, v1, 2)], c, o)
ground2(U0, V0, 126, 178, '#EADFC6'); [d.line([P(i, V0, 2), P(i, 178, 2)], fill='#D5C8AA') for i in range(U0 + 6, 126, 6)]   # 台所の床
ground2(146, 214, 164, V1, '#A9A3AE', INK)   # 玄関
# 奥の壁2枚
poly([P(U0, V0, 2), P(U1, V0, 2), P(U1, V0, HH), P(U0, V0, HH)], '#FBE9C6', INK)
poly([P(U0, V1, 2), P(U0, V0, 2), P(U0, V0, HH), P(U0, V1, HH)], '#EBD2A8', INK)
box(U0 - 3, V0 - 3, U1, V0, HH - 1, HH + 2, '#B9703C', hide=False); box(U0 - 3, V0 - 3, U0, V1, HH - 1, HH + 2, '#B9703C', hide=False)
box(U1 - 2, V0 - 3, U1 + 1, V0, 0, HH + 2, '#B9703C', hide=False); box(U0 - 3, V1 - 2, U0, V1 + 1, 0, HH + 2, '#B9703C', hide=False)
win = lambda f, k, a, b: (f(k, a, b, 14, 26, '#A9DCF2', '#8A5230'), f(k, a + 2, b - 2, 14, 18, '#7CC061'), f(k, (a + b) / 2 - .5, (a + b) / 2 + .5, 14, 26, '#8A5230'))
win(onfront, V0, 92, 110); win(onfront, V0, 144, 160); win(onside, U0, 194, 214)
onside(U0, 191, 194, 11, 28, '#F7F1DE', '#C9B48A'); onside(U0, 214, 217, 11, 28, '#F7F1DE', '#C9B48A')
onfront(V0, 141, 144, 11, 28, '#7FB2E6', '#41699A'); onfront(V0, 160, 163, 11, 28, '#7FB2E6', '#41699A')
onside(U0, 182, 187, 17, 25, '#F8D848', INK)     # 壁の絵
# 台所
box(88, V0, 114, 168, 2, 13, '#C6C8D2', '#E08E3A', '#B86E2C'); ground3 = lambda u0, v0, u1, v1, z, c, o=None: poly([P(u0, v0, z), P(u1, v0, z), P(u1, v1, z), P(u0, v1, z)], c, o)
ground3(91, 160, 99, 166, 13, '#8E93A3', INK); box(104, 160, 110, 166, 13, 17, '#E0633A', hide=False)
box(115, V0, 125, 168, 2, 26, '#F4F1EA', '#DEDAD2', '#BFB9B6'); onfront(168, 116, 124, 16, 16.5, INK)
# 仕切り
box(127, V0, 129, 184, 2, 16, '#B9703C', '#E9CF9F', '#D8B988')
# 子どもの場所
box(150, V0 + 1, 168, 184, 2, 8, '#7DB4E4', '#4F86BE', '#3F6E9E'); ground3(151, V0 + 2, 167, 166, 8, '#FFFFFF', '#9AA8BC')
[d.point(P(R.randint(152, 166), R.randint(170, 182), 8), fill='#FFE88A') for _ in range(9)]
box(131, V0, 145, 167, 2, 12, '#C98540', '#A8682E', '#8A5426'); box(138, 160, 143, 164, 12, 14, '#E0594B', hide=False)
# 居間
ground2(104, 196, 138, 221, '#F3E3B4', '#9ABF5A'); ground2(107, 199, 135, 218, '#FAF0CC', '#C8D98A')
box(U0 + 1, 194, U0 + 12, 222, 2, 9, '#7CC04A', '#5E9C3A', '#4C8232'); box(U0 + 1, 194, U0 + 4, 222, 2, 16, '#8FD05A', '#5E9C3A', '#6AAC42', hide=False)
box(112, 203, 126, 214, 5, 8, '#B9743A', '#96592A', '#7C4822'); ground3(117, 206, 121, 210, 8, '#FFFFFF', '#C9B48A')
box(U0 + 1, 178, U0 + 9, 192, 2, 9, '#A8682E', '#8A5426', '#744520'); onside(U0 + 8, 181, 191, 10, 19, '#2F5F62', INK)
# 手前の低い壁
box(U0, V1 - 1, 145, V1 + 1, 0, 7, '#B9703C', '#F1DCB0', '#D8B988'); box(165, V1 - 1, U1 + 1, V1 + 1, 0, 7, '#B9703C', '#F1DCB0', '#D8B988')
box(U1 - 1, V0, U1 + 1, V1 + 1, 0, 7, '#B9703C', '#F1DCB0', '#D8B988')
# 庭と門
for i in range(4):
    x, y = P(155, 231 + i * 7); d.ellipse([x - 5, y - 2, x + 5, y + 2], fill='#D8D2C6', outline='#9A948C')
tree(92, 243, 8, 7); bush(112, 244, 5, fl='#F58FB0'); bush(122, 246, 4, fl='#FFFFFF'); bush(134, 245, 5, fl='#F2A03C'); bush(172, 238, 4, fl='#F58FB0')
hedge(78, 250, 145, 254); hedge(166, 250, 180, 254)
flush()
for u in (145, 162):
    box(u, 249, u + 4, 254, 0, 13, '#D8D2C6', '#BDB6AC', '#9A948C')

# ---- 公園 ----
ground(228, 98, 372, 254, '#9BD26C', '#6FA94C'); _hedge(228, 100, 372, 104, 9)
ground(238, 236, 254, 254, '#EBD9A4')
poly([P(238, 238), P(238, 196), P(252, 178), P(318, 178), P(326, 190), P(322, 226), P(300, 238)], '#EBD9A4')
for _ in range(70):
    u, v = R.uniform(242, 318), R.uniform(184, 234); x, y = P(u, v); d.line([x, y, x + 1, y], fill=R.choice(('#DCC68C', '#F6E9C0')))
for u, v in ((240, 114), (264, 112), (290, 114), (316, 112), (342, 114), (362, 128), (364, 158)):
    tree(u, v, 11, 10, R.choice(('#5FAE45', '#74B848')), '#F6B4CC' if u in (264, 316) else None)
flush()
def bar(a, b, w=2, c='#4F7FC0'):
    d.line([a, b], fill=INK, width=w + 2); d.line([a, b], fill=c, width=w)
# すべり台
box(236, 150, 246, 160, 0, 22, '#F2C23C', '#E0594B', '#B8443A'); poly([P(246, 151, 22), P(246, 159, 22), P(272, 159, 1), P(272, 151, 1)], '#8FC7EC', INK); d.line([P(246, 155, 22), P(271, 155, 2)], fill='#D4ECFA')
occ([P(246, 160), P(272, 160)], [P(246, 151, 22), P(246, 159, 22), P(272, 159, 1), P(272, 151, 1)])
# ぶらんこ
shade(300, 150, 336, 156)
for u in (300, 336):
    bar(P(u, 146), P(u, 153, 30)); bar(P(u, 160), P(u, 153, 30))
bar(P(300, 153, 30), P(336, 153, 30))
for u in (311, 325):
    for k in (-3, 3):
        d.line([P(u + k, 153, 30), P(u + k, 153, 8)], fill='#6A6470')
    box(u - 4, 151, u + 4, 155, 7, 8, '#E0594B', hide=False)
# 鉄棒（ひなたがぶら下がる）
BAR = (276, 196)
for a, h in ((264, 25), (288, 25), (306, 17)):
    x, y = P(a, 196)
    bar((x, y), (x, y - h), 1, '#5E8FD0')
bar(P(264, 196, 25), P(288, 196, 25), 1, '#E4E6EE'); bar(P(288, 196, 17), P(306, 196, 17), 1, '#E4E6EE')
# 砂場・ベンチ・水のみ場
box(326, 200, 356, 226, 0, 2, '#F6E6B0', '#A8764A', '#8A5C38', hide=False); box(337, 208, 343, 214, 2, 6, '#E9D08C', hide=False); box(348, 216, 351, 219, 2, 6, '#E0594B', hide=False)
box(262, 243, 284, 248, 4, 6, '#C98540', '#A8682E', '#8A5426')
tree(306, 246, 10, 10); tree(344, 246, 11, 10, '#74B848'); bush(296, 248, 5, fl='#FFFFFF'); bush(322, 249, 5, fl='#F58FB0')
hedge(228, 250, 238, 254); hedge(255, 250, 372, 254)
flush()
for u in (236, 254):
    box(u, 249, u + 4, 254, 0, 15, '#D8D2C6', '#BDB6AC', '#9A948C')

# ---- 手前（道の向こう側） ----
pole(228, 260); pole(76, 260); pole(228, 160)
ground(40, 298, 122, 366, '#C9A46A', '#9A7848')              # 畑
for i in range(304, 366, 8):
    d.line([P(44, i), P(120, i)], fill='#A8834E')
    for u in range(48, 120, 7):
        x, y = P(u, i); d.ellipse([x - 2, y - 3, x + 1, y], fill=R.choice(('#5FAE45', '#7CC04A'))); d.point((x, y - 3), fill='#C8EE8A')
shop_(134, 306, 176, 352); tree(128, 366, 9, 9); tree(172, 366, 8, 8)
house(110, 376, 170, 426, roof='#5E9A7A', wall='#F3EAD6')
hedge(228, 298, 420, 302, 5)
for a in ((240, 326, 298, 372, '#5F7FB8', '#F3EAD6'), (324, 326, 384, 374, '#C9604E', '#F6E3BE'), (240, 396, 298, 444, '#C98A3E', '#F6E3BE'), (324, 396, 388, 444, '#8A6FA8', '#F3EAD6'), (412, 326, 470, 372, '#5E9A7A', '#F6E3BE'), (390, 170, 442, 230, '#C98A3E', '#F6E3BE'), (390, 110, 440, 152, '#5F7FB8', '#F6E3BE')):
    house(*a[:4], roof=a[4], wall=a[5])
for u, v in ((232, 314), (310, 316), (312, 352), (400, 314), (232, 384), (310, 388), (312, 430), (398, 392), (384, 160), (382, 214), (228, 450), (330, 466)):
    tree(u, v, 9, 9, R.choice(('#5FAE45', '#74B848')))
for u, v, c in ((262, 312, '#F58FB0'), (286, 314, '#FFFFFF'), (346, 314, '#F2A03C'), (368, 312, '#F58FB0'), (262, 386, '#FFFFFF'), (350, 386, '#F58FB0')):
    bush(u, v, 5, fl=c)
hedge(384, 250, 460, 254)
flush()
# 赤い車（家の前の道の向こう）
u, v = 96, 279
shade(u + 2, v, u + 27, v + 9); box(u, v, u + 25, v + 8, 2, 8, '#E0594B', '#C9453A', '#A83A34'); box(u + 6, v + 1, u + 19, v + 7, 8, 13, '#E9766A', '#9CCBE8', '#7FA8C8', hide=False)
for k in (u + 5, u + 19):
    x, y = P(k, v + 8, 2); d.ellipse([x - 2, y - 2, x + 2, y + 2], fill='#2A2430')

# ---- 通り道と立ち位置（画面の座標で書き出す） ----
Q = lambda u, v, z=0: [round(P(u, v, z)[0]), round(P(u, v, z)[1])]
nodes = {'in': [*Q(150, 208, 2)], 'kit': [*Q(120, 188, 2), 'in'], 'liv': [*Q(136, 194, 2), 'in'], 'gen': [*Q(155, 220, 2), 'in'], 'gate': [*Q(156, 252), 'gen'], 'st': [*Q(156, 259), 'gate'],
         'c1': [*Q(186, 259), 'st'], 'c2': [*Q(220, 259), 'c1'], 'pk': [*Q(247, 259), 'c2'], 'pin': [*Q(247, 238), 'pk']}
spots = {'cook': [*Q(101, 173, 2), 'kit', 'ny', 'workB'], 'fridge': [*Q(118, 174, 2), 'kit', 'ny', 'stand'], 'table': [*Q(134, 208, 2), 'liv', 'nx', 'workB'], 'sofa': [*Q(98, 208, 2), 'liv', 'px', 'sitF'],
         'rug': [*Q(120, 220, 2), 'liv', 'px', 'floorF'], 'toy': [*Q(143, 178, 2), 'liv', 'px', 'floorF'], 'door': [*Q(150, 214, 2), 'in', 'py', 'stand'], 'greet': [*Q(156, 206, 2), 'in', 'nx', 'stand'], 'mgreet': [*Q(134, 204, 2), 'in', 'px', 'stand'],
         'see': [*Q(256, 224), 'pin', 'ny', 'stand'], 'meet': [*Q(264, 212), 'pin', 'px', 'stand'], 'bar': [*Q(*BAR, 3), 'pin', 'py', 'happy'], 'side': [*Q(286, 214), 'pin', 'py', 'stand'], 'bye': [*Q(252, 236), 'pin', 'py', 'happy']}
os.makedirs(OUT, exist_ok=True)
im = im.quantize(96, Image.MEDIANCUT, dither=0).convert('RGB')
im.save(os.path.join(OUT, 'town_0.webp'), 'WEBP', lossless=True)
json.dump({'img': 'town_0.webp', 'w': W, 'h': H, 'home': Q(126, 200, 6), 'park': Q(270, 208, 8), 'both': [190, 226], 'hang': 6, 'open': ['pin'], 'nodes': nodes, 'spots': spots, 'occ': OCC}, open(os.path.join(OUT, 'map.json'), 'w'), separators=(',', ':'))
print('town_0.webp', os.path.getsize(os.path.join(OUT, 'town_0.webp')), '重なり', len(OCC))
