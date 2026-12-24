#!/usr/bin/env python3
"""【参考の控え】A案：正面から見た家の断面＋街の絵を描く。2026-12-24 に作者がB案（斜め上からの箱庭。src/index.html の「近所の街」）に決定。使い方：python3 tools/town_side_draw.py
tools/town_guide/plan_a/town_0.webp（336×400ドット）と map.json（通り道・立ち位置）を書き出す。
縦長の画面に合わせ、街を2段にしている：手前の段＝実家と公園、坂の上の段＝商店と学校。
別の絵に替えるときは、town_0.webp を差し替え、map.json の座標を合わせる。ゲームの中身は変えなくてよい"""
import json, os, random
from PIL import Image, ImageDraw
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H, G, U = 336, 400, 352, 192          # G：手前の段の地面、U：坂の上の段の地面
im = Image.new('RGB', (W, H), '#A9DCF2')
d = ImageDraw.Draw(im)
R = random.Random(5)
INK = '#3A2218'
rgb = lambda c: tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) if isinstance(c, str) else c
mix = lambda a, b, t: tuple(round(rgb(a)[i] + (rgb(b)[i] - rgb(a)[i]) * t) for i in range(3))


def B(x, y, w, h, c, o=INK):
    d.rectangle([x, y, x + w - 1, y + h - 1], fill=c, outline=o)


def win(x, y, w=20, h=20, out='#9CCBE8'):
    B(x, y, w, h, out); d.rectangle([x + 2, y + 2, x + w // 2 - 3, y + 6], fill='#E4F4FC'); d.line([x + w // 2, y, x + w // 2, y + h - 1], fill=INK); d.line([x - 1, y + h, x + w, y + h], fill='#FFF6E4')


def tree(x, y, r=17, h=18, c='#5FAE45', fl=None):
    d.rectangle([x - 3, y - h - 4, x + 2, y], fill='#8A5A34', outline=INK)
    dk, lt, ol = mix(c, '#1F5A3A', .45), mix(c, '#E8F58A', .45), mix(c, '#12382A', .8)
    L = [(0, -h - r, r), (-r * .65, -h - r * .5, r * .68), (r * .65, -h - r * .45, r * .68)]
    for g, col in ((1, ol), (0, dk)):
        for a, b, q in L:
            d.ellipse([x + a - q - g, y + b - q - g, x + a + q + g, y + b + q + g], fill=col)
    for a, b, q in L:
        d.ellipse([x + a - q, y + b - q, x + a + q - 3, y + b + q - 6], fill=c)
        for _ in range(int(q * 1.6)):
            X, Y = x + a + R.uniform(-q * .7, q * .3), y + b + R.uniform(-q * .8, q * .1); d.line([X, Y, X + 2, Y], fill=fl if fl and _ % 2 else lt)


def hedge(x0, x1, y, h=10):
    c = '#6DB84C'; B(x0, y - h, x1 - x0, h, mix(c, '#1F5A3A', .35), mix(c, '#12382A', .8)); d.rectangle([x0 + 1, y - h + 1, x1 - 2, y - h + 4], fill=c)
    for _ in range((x1 - x0) // 4):
        X = R.randrange(x0 + 2, x1 - 4); d.line([X, y - h + 2, X + 1, y - h + 2], fill=mix(c, '#E8F58A', .5))


# ---- 空・遠くの町 ----
for y in range(0, U):
    d.line([0, y, W, y], fill=mix('#8CCBEE', '#DDF3F6', min(1, y // 8 * 8 / 110)))
for x, y, k in ((34, 40, .9), (124, 52, .6), (226, 38, .9), (306, 54, .7)):
    for a, b, q in ((0, 0, 11), (-13, 4, 8), (14, 3, 9), (26, 6, 6)):
        d.ellipse([x + (a - q) * k, y + (b - q) * k, x + (a + q) * k, y + (b + q) * k], fill='#FFFFFF')
    d.rectangle([x - 21 * k, y + 5 * k, x + 32 * k, y + 13 * k], fill='#FFFFFF')
for x in range(-20, W + 60, 80):
    d.ellipse([x - 62, 88 + x * 7 % 19, x + 62, 230], fill='#A5D6B0')
for x in range(-10, W, 30):
    h = 18 + x * 13 % 15; y = 150 - h; c = ('#C9B7B0', '#B9C3D0', '#D0C4A8')[x // 30 % 3]
    d.rectangle([x, y, x + 24, U], fill=mix(c, '#DDF3F6', .25)); d.polygon([(x - 3, y), (x + 12, y - 11), (x + 27, y)], fill=mix(c, '#6A7A9A', .35))

# ---- 坂の上の段：商店・学校 ----
d.rectangle([0, U - 12, W, U], fill='#8ED062')


def shop(x, w, y0, wall, aw, items, roof):
    top = U - y0
    B(x, top, w, y0, wall); B(x - 3, top - 5, w + 6, 7, roof); win(x + 6, top + 6, 14, 11); win(x + w - 20, top + 6, 14, 11)
    B(x + 5, U - 26, w - 28, 16, '#BFE4F2'); B(x + 5, U - 12, w - 28, 12, '#B9743A'); B(x + w - 19, U - 27, 14, 27, '#8A5A34'); B(x + w - 16, U - 24, 8, 10, '#BFE4F2')
    for i, k in enumerate(range(x + 7, x + w - 27, 6)):
        d.ellipse([k, U - 17, k + 4, U - 13], fill=items[i % len(items)], outline=INK)
    n, y = 7, U - 40
    for i in range(n):
        a, b = x - 2 + (w + 3) * i // n, x - 2 + (w + 3) * (i + 1) // n; c = aw if i % 2 else '#FFF6E4'
        d.rectangle([a, y, b, y + 8], fill=c); d.pieslice([a, y + 5, b, y + 12], 0, 180, fill=c)
    d.line([x - 2, y, x + w + 1, y], fill=INK); d.line([x - 2, y, x - 2, y + 8], fill=INK); d.line([x + w + 1, y, x + w + 1, y + 8], fill=INK)
    B(x + w // 2 - 15, top - 16, 30, 13, '#FFF3D0')
    for i, k in enumerate((-10, -2, 6)):
        d.ellipse([x + w // 2 + k, top - 12, x + w // 2 + k + 5, top - 7], fill=items[i % len(items)], outline=INK)


tree(4, U - 1, 11, 12); shop(16, 52, 66, '#F6E3BE', '#E0594B', ('#E8A84A', '#D9804A', '#F2C86A'), '#C98A5A'); shop(76, 52, 60, '#F3EAD6', '#5E9A7A', ('#E0594B', '#7CC04A', '#F2A03C'), '#6A8AA8')
S0 = 142
B(S0, U - 74, 112, 74, '#F7EBD2'); B(S0 - 3, U - 78, 118, 6, '#8FA3B8'); B(S0 + 42, U - 94, 28, 94, '#FFF6E4'); B(S0 + 39, U - 98, 34, 6, '#8FA3B8')
x, y = S0 + 56, U - 80; d.ellipse([x - 7, y - 7, x + 7, y + 7], fill='#FFFFFF', outline=INK); d.line([x, y - 4, x, y, x + 3, y], fill=INK)
for y in (U - 66, U - 42):
    for x in (6, 24, 74, 92):
        win(S0 + x, y, 14, 13)
win(S0 + 48, U - 64, 16, 12); B(S0 + 47, U - 32, 19, 32, '#7A5A48'); d.line([S0 + 56, U - 32, S0 + 56, U - 1], fill=INK)
tree(S0 + 8, U - 2, 10, 10); tree(S0 + 104, U - 2, 10, 10, '#74B848', '#F6B4CC')
for a, b in ((S0 - 4, S0 + 38), (S0 + 76, S0 + 118)):
    B(a, U - 11, b - a, 11, '#D8D2C6'); d.line([a + 1, U - 7, b - 2, U - 7], fill='#BDB6AC')
for x in (S0 + 36, S0 + 71):
    B(x, U - 21, 7, 21, '#C6BFB2'); B(x - 1, U - 23, 9, 4, '#D8D2C6')
def home(x, U, r, w):                                   # よその家
    B(x, U - 40, 32, 40, w); d.polygon([(x - 5, U - 40), (x + 4, U - 58), (x + 27, U - 58), (x + 36, U - 40)], fill=r, outline=INK)
    for k in (1, 2):
        d.line([x - 5 + 3 * k, U - 40 - 6 * k, x + 36 - 3 * k, U - 40 - 6 * k], fill=mix(r, '#1A1A3A', .28))
    win(x + 5, U - 33, 12, 11); B(x + 20, U - 22, 9, 22, '#9A6238')


home(268, U, '#8A6FA8', '#F3EAD6'); home(308, U, '#5E9A7A', '#F6E3BE')
# 坂の上の道
d.rectangle([0, U, W, U + 4], fill='#E9DFC8'); d.line([0, U, W, U], fill=INK); d.rectangle([0, U + 5, W, U + 14], fill='#B9B6BE'); d.line([0, U + 5, W, U + 5], fill='#A79C8C')
for x in range(4, W, 20):
    d.line([x, U + 10, x + 8, U + 10], fill='#F4F0E4')
# 坂（草の斜面）
d.rectangle([0, U + 15, W, G], fill='#74BC52'); d.rectangle([0, U + 15, W, U + 18], fill='#A8D978'); d.line([0, U + 15, W, U + 15], fill='#A79C8C')
for x in range(0, W, 12):                                # ガードレール
    d.rectangle([x + 5, U + 8, x + 6, U + 15], fill='#D8DCE2')
d.rectangle([0, U + 7, W, U + 9], fill='#FFFFFF'); d.line([0, U + 10, W, U + 10], fill='#A9AEBC')
for _ in range(330):
    x, y = R.randrange(W), R.randrange(U + 21, G - 14); d.line([x, y, x + 2, y], fill=R.choice(('#63A846', '#8ACB62', '#63A846')))
for y in range(U + 44, G - 20, 30):                      # 斜面の段
    for x in range(0, W, 3):
        d.point((x, y + (x // 9 * 5) % 4), fill='#5C9F42')
def bush(x, y, r=7, fl=None):
    c = '#5FAE45'; d.ellipse([x - r - 1, y - r - 2, x + r + 1, y + 2], fill=mix(c, '#12382A', .8)); d.ellipse([x - r, y - r - 1, x + r, y + 1], fill=mix(c, '#1F5A3A', .35)); d.ellipse([x - r, y - r - 1, x + r - 2, y - 2], fill=c)
    for _ in range(r):
        X, Y = x + R.randint(-r + 2, r - 3), y - R.randint(1, r); d.rectangle([X, Y, X + 1, Y + (1 if fl else 0)], fill=fl or mix(c, '#E8F58A', .5))
# 坂の階段（商店・学校の段へ）
for i in range(18):
    y = U + 16 + i * 8; w = 20 + i // 3
    if y < G - 10:
        d.rectangle([254 - w // 2, y, 254 + w // 2, y + 7], fill='#D8D2C6'); d.line([254 - w // 2, y + 6, 254 + w // 2, y + 6], fill='#A79C8C'); d.line([254 - w // 2, y + 7, 254 + w // 2, y + 7], fill='#8A8078')
d.line([244, U + 16, 240, G - 12], fill=INK); d.line([264, U + 16, 268, G - 12], fill=INK)
T = 282                                                 # 坂の途中の段：近所の家
d.rectangle([166, T, W, T + 5], fill='#E9DFC8'); d.line([166, T, W, T], fill='#A79C8C'); d.line([166, T + 6, W, T + 6], fill='#5C9F42')
tree(172, T, 9, 10); tree(238, T, 8, 9, '#74B848'); home(186, T, '#5F7FB8', '#F3EAD6'); home(276, T, '#C98A3E', '#F6E3BE'); tree(324, T, 11, 12, '#74B848', '#F6B4CC')
for x, y, f in ((180, 224, '#F58FB0'), (226, 220, None), (284, 222, '#FFFFFF'), (322, 226, None), (228, T, '#F58FB0'), (316, T, '#FFFFFF')):
    bush(x, y, 6, f)

# ---- 手前の段：地面・歩道・道 ----
d.rectangle([0, G - 14, W, G], fill='#9BD26C'); d.line([0, G - 14, W, G - 14], fill='#5C9F42')
d.rectangle([166, G - 9, W, G + 8], fill='#EBD9A4'); d.line([166, G - 9, W, G - 9], fill='#D3BE84')
for _ in range(60):
    x, y = R.randrange(168, W), R.randrange(G - 7, G + 7); d.line([x, y, x + 1, y], fill=R.choice(('#DCC68C', '#F6E9C0')))
d.rectangle([0, G, 165, G + 8], fill='#9BD26C')
d.rectangle([0, G + 9, W, G + 18], fill='#E9DFC8'); d.line([0, G + 9, W, G + 9], fill='#A79C8C')
for x in range(0, W, 14):
    d.line([x, G + 10, x, G + 18], fill='#D3C7AC')
d.rectangle([0, G + 19, W, G + 41], fill='#B9B6BE'); d.rectangle([0, G + 19, W, G + 20], fill='#A79C8C')
for x in range(6, W, 28):
    d.rectangle([x, G + 30, x + 13, G + 31], fill='#F4F0E4')
d.rectangle([0, G + 42, W, H], fill='#86C45A'); d.line([0, G + 42, W, G + 42], fill='#A79C8C')

# ---- 実家の断面（2階建て） ----
X0, X1 = 6, 160
F1, F2, FH = G + 2, G - 54, 56               # 1階・2階の床（足もとの高さ）、階の高さ
TOP = F2 - FH + 4
d.polygon([(X0 - 6, TOP), (X0 + 24, TOP - 28), (X1 - 24, TOP - 28), (X1 + 6, TOP)], fill='#C9604E', outline=INK)
for i in range(1, 5):
    y = TOP - 28 + i * 6; k = 30 * i * 6 / 28; d.line([X0 + 25 - k, y, X1 - 25 + k, y], fill='#A84C40')
d.line([X0 + 25, TOP - 27, X1 - 25, TOP - 27], fill='#E8998A'); B(X0 - 6, TOP - 1, X1 - X0 + 13, 5, '#B9703C')
B(X0, TOP + 3, X1 - X0, F2 - TOP, '#FBE9C6'); B(X0, F2, X1 - X0, F1 - F2 + 2, '#FBE9C6')
d.rectangle([76, TOP + 4, X1 - 2, F2 - 1], fill='#D6E6F4'); d.rectangle([X0 + 1, F2 + 4, 58, F1 - 1], fill='#F4EEDC')
for y in range(F2 + 10, F1 - 2, 7):
    d.line([X0 + 1, y, 58, y], fill='#E2D9C0')
B(X0, F2 - 1, X1 - X0, 6, '#D9A05A'); B(X0, F2 + 3, X1 - X0, 3, '#B9703C'); B(X0, F1 - 1, X1 - X0 + 6, 6, '#D9A05A')
B(X0, TOP + 3, 4, F1 - TOP - 2, '#B9703C'); B(X1 - 4, TOP + 3, 4, F2 - TOP + 12, '#B9703C'); B(73, TOP + 3, 4, F2 - TOP - 3, '#B9703C')
# 玄関：右の壁があいていて、そのまま外へ出る
B(X1 - 6, F1 - 36, 20, 4, '#C9604E'); d.line([X1 + 4, F1 - 33, X1, F1 - 28], fill=INK); B(X1 - 3, F1 - 33, 3, 6, '#B9703C'); d.rectangle([X1 - 14, F1 - 1, X1 + 4, F1 + 1], fill='#A9A3AE')
B(X1 + 6, F1 - 12, 7, 5, '#E0594B'); d.line([X1 + 9, F1 - 7, X1 + 9, F1 + 3], fill=INK)     # 郵便受け
# 2階
win(18, TOP + 14, 18, 17); B(44, F2 - 28, 27, 28, '#C98540'); d.line([57, F2 - 28, 57, F2 - 1], fill=INK); d.point([(55, F2 - 14), (60, F2 - 14)], fill='#F8D848'); B(12, F2 - 11, 28, 11, '#F2F0E8'); B(12, F2 - 15, 10, 6, '#FFFFFF')
win(124, TOP + 13, 18, 17); d.rectangle([120, TOP + 12, 123, TOP + 32], fill='#7FB2E6', outline='#41699A'); d.rectangle([142, TOP + 12, 145, TOP + 32], fill='#7FB2E6', outline='#41699A')
B(134, F2 - 14, 22, 14, '#4F86BE'); B(134, F2 - 16, 22, 7, '#7DB4E4'); B(146, F2 - 19, 9, 6, '#FFFFFF'); B(79, F2 - 16, 18, 16, '#C98540'); B(82, F2 - 21, 5, 6, '#E0594B'); B(88, F2 - 20, 7, 5, '#F2C23C'); B(102, TOP + 14, 11, 9, '#FFF6E4'); d.line([104, TOP + 20, 107, TOP + 16, 110, TOP + 20], fill='#5FAE45')
# 1階
B(12, F1 - 17, 28, 17, '#E08E3A'); B(12, F1 - 20, 28, 4, '#C6C8D2'); B(15, F1 - 25, 9, 6, '#E0633A'); B(26, F1 - 41, 12, 5, '#8E93A3'); B(42, F1 - 34, 14, 34, '#F4F1EA'); d.line([43, F1 - 22, 54, F1 - 22], fill=INK); win(12, F2 + 10, 12, 10)
win(68, F2 + 10, 20, 13); B(61, F1 - 12, 28, 12, '#5E9C3A'); B(61, F1 - 21, 28, 10, '#7CC04A'); B(93, F1 - 9, 17, 3, '#B9743A'); B(95, F1 - 6, 3, 6, '#96592A'); B(105, F1 - 6, 3, 6, '#96592A'); d.ellipse([99, F1 - 12, 104, F1 - 9], fill='#FFFFFF', outline=INK)
d.rectangle([92, F2 + 6, 102, F2 + 9], fill='#FFE9A0', outline=INK)
# 階段：1階の右（138）から2階の左（108）へ
SA, SB, N = 138, 106, 9
d.rectangle([SB - 4, F2 + 2, SB + 11, F2 + 5], fill='#FBE9C6')
for i in range(N):
    x = SA - (SA - SB) * (i + 1) / N; y = F1 - (F1 - F2) * (i + 1) / N
    d.rectangle([x, y, x + (SA - SB) / N + 1, y + 7], fill='#C98540', outline=INK)
d.line([SA + 2, F1 - 16, SB + 2, F2 - 16], fill='#8A5230', width=2); d.line([SA + 2, F1 - 16, SA + 2, F1 - 1], fill='#8A5230'); d.line([SB + 2, F2 - 16, SB + 2, F2 - 1], fill='#8A5230')

# ---- 公園 ----
def bar(L, c='#4F7FC0', w=2):
    d.line(L, fill=INK, width=w + 2); d.line(L, fill=c, width=w)


bush(182, G - 4, 7, '#F58FB0'); tree(326, G - 3, 13, 15, '#74B848', '#F6B4CC')
BX = 224                                                 # 鉄棒のまん中
for x, h in ((BX - 12, 36), (BX + 12, 36), (BX + 28, 24)):
    bar([(x, G + 1), (x, G - h)])
bar([(BX - 12, G - 36), (BX + 12, G - 36)], '#E4E6EE'); bar([(BX + 12, G - 24), (BX + 28, G - 24)], '#E4E6EE')
for a in (268, 306):
    bar([(a - 6, G + 2), (a, G - 40)]); bar([(a + 6, G + 2), (a, G - 40)])
bar([(268, G - 40), (306, G - 40)])
for x in (276, 290):
    d.line([x, G - 38, x, G - 11], fill='#6A6470'); d.line([x + 8, G - 38, x + 8, G - 11], fill='#6A6470'); B(x - 1, G - 12, 11, 4, '#E0594B')
B(316, G - 6, 20, 4, '#C98540'); B(318, G - 3, 3, 6, '#8A5426'); B(331, G - 3, 3, 6, '#8A5426')
B(168, G - 14, 6, 20, '#C6BFB2'); B(167, G - 16, 8, 4, '#D8D2C6')      # 公園の入り口の石

# ---- 通り道と立ち位置 ----
A, F, P, K = F1, F2, G + 5, None
nodes = {'st1': [137, A], 'st2': [106, F, 'st1'], 'room': [118, F, 'st2'], 'liv': [100, A, 'st1'], 'kit': [48, A, 'liv'], 'out': [170, P - 1, 'st1'], 'pin': [190, P, 'out']}
spots = {'cook': [28, A, 'kit', 'ny', 'workB'], 'fridge': [48, A, 'kit', 'ny', 'stand'], 'table': [102, A + 1, 'liv', 'py', 'stand'], 'sofa': [75, A, 'liv', 'px', 'sitF'], 'rug': [92, F, 'room', 'px', 'stand'], 'toy': [124, F, 'room', 'px', 'floorF'],
         'greet': [132, A + 1, 'st1', 'py', 'sideS'], 'mgreet': [108, A + 1, 'liv', 'px', 'sideS'], 'see': [190, P, 'pin', 'px', 'sideS'], 'meet': [194, P, 'pin', 'px', 'sideS'], 'bar': [BX, G + 2, 'pin', 'py', 'hang'], 'side': [218, P + 1, 'pin', 'py', 'sideS'], 'bye': [206, P, 'pin', 'py', 'wave']}
out = os.path.join(ROOT, 'tools/town_guide/plan_a'); os.makedirs(out, exist_ok=True)
im.save(out + '/town_0.webp', 'WEBP', lossless=True)
json.dump({'img': 'town_0.webp', 'w': W, 'h': H, 'side': 1, 'sky': '#8CCBEE', 'dusk': 118, 'home': [120, 300], 'park': [216, 310], 'both': [120, 300], 'glow': [83, 300], 'hang': 14, 'open': ['liv', 'kit', 'room', 'pin'], 'nodes': nodes, 'spots': spots, 'occ': []}, open(out + '/map.json', 'w'), separators=(',', ':'))
print('town_0.webp', os.path.getsize(out + '/town_0.webp'))
