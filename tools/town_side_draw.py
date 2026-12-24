#!/usr/bin/env python3
"""視点くらべのA案（正面から見た家の断面＋横に続く街）の静止画を描く。使い方：python3 tools/town_side_draw.py
tools/town_guide/side.png（800×360ドット）を書き出す。B案の絵は tools/town_draw.py。人の大きさは両案とも同じ"""
import os, random, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
W, H, G = 800, 360, 300          # G：地面の高さ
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
for y in range(0, G):
    d.line([0, y, W, y], fill=mix('#8CCBEE', '#DDF3F6', min(1, y // 12 * 12 / 230)))
for x, y, k in ((40, 34, 1), (150, 66, .7), (262, 28, 1.1), (400, 58, .8), (520, 30, 1), (690, 52, 1.1), (770, 24, .7)):
    for a, b, q in ((0, 0, 11), (-13, 4, 8), (14, 3, 9), (26, 6, 6)):
        d.ellipse([x + (a - q) * k, y + (b - q) * k, x + (a + q) * k, y + (b + q) * k], fill='#FFFFFF')
    d.rectangle([x - 21 * k, y + 5 * k, x + 32 * k, y + 13 * k], fill='#FFFFFF')
for x in range(-20, W + 60, 90):
    d.ellipse([x - 70, 212 + x * 7 % 23, x + 70, 330], fill='#A5D6B0')
for x in range(-10, W, 34):
    h = 18 + x * 13 % 17; y = 262 - h; c = ('#C9B7B0', '#B9C3D0', '#D0C4A8')[x // 34 % 3]
    d.rectangle([x, y, x + 26, 300], fill=mix(c, '#DDF3F6', .25)); d.polygon([(x - 3, y), (x + 13, y - 12), (x + 29, y)], fill=mix(c, '#6A7A9A', .35))
# ---- 地面・歩道・道 ----
d.rectangle([0, G - 14, W, G], fill='#8ED062'); d.rectangle([0, G, W, G + 13], fill='#E9DFC8'); d.line([0, G, W, G], fill=INK)
for x in range(0, W, 16):
    d.line([x, G + 1, x, G + 13], fill='#D3C7AC')
d.rectangle([0, G + 14, W, G + 44], fill='#B9B6BE'); d.rectangle([0, G + 14, W, G + 15], fill='#A79C8C')
for x in range(6, W, 28):
    d.rectangle([x, G + 29, x + 13, G + 30], fill='#F4F0E4')
d.rectangle([0, G + 45, W, H], fill='#86C45A'); d.rectangle([0, G + 44, W, G + 45], fill='#A79C8C')
for _ in range(160):
    x, y = R.randrange(W), R.randrange(G + 47, H); d.line([x, y, x + 1, y], fill='#97D168')

# ---- 家の断面（2階建て） ----
X0, X1, F2, F1 = 22, 212, 176, 238          # 左右、2階の天井、1階の天井
d.polygon([(X0 - 14, F2), (X0 + 36, 134), (X1 - 36, 134), (X1 + 14, F2)], fill='#C9604E', outline=INK)
for i in range(1, 6):
    y = 134 + i * 7; k = 50 * i * 7 / 42; d.line([X0 + 37 - k, y, X1 - 37 + k, y], fill='#A84C40')
d.line([X0 + 37, 135, X1 - 37, 135], fill='#E8998A'); B(X0 - 14, F2 - 2, X1 - X0 + 28, 5, '#B9703C')
B(X0, F2 + 2, X1 - X0, F1 - F2 - 1, '#FBE9C6'); B(X0, F1, X1 - X0, G - F1 + 1, '#FBE9C6')
d.rectangle([118, F2 + 3, X1 - 2, F1 - 6], fill='#D6E6F4'); d.rectangle([X0 + 1, F1 + 1, 96, G - 6], fill='#F4EEDC')
for y in range(F1 + 4, G - 6, 8):
    d.line([X0 + 1, y, 96, y], fill='#E2D9C0')
for y in (F1 - 5, G - 5):
    B(X0, y, X1 - X0, 6, '#D9A05A')
B(X0, F1, X1 - X0, 4, '#B9703C'); B(X0, F2 + 2, 4, G - F2 - 1, '#B9703C'); B(X1 - 4, F2 + 2, 4, G - F2 - 1, '#B9703C'); B(115, F2 + 2, 4, F1 - F2 - 6, '#B9703C')
# 2階：親の部屋・子どもの部屋
win(38, 192); B(72, 205, 36, 28, '#C98540'); d.line([90, 205, 90, 232], fill=INK); d.point([(87, 219), (93, 219)], fill='#F8D848'); B(28, 222, 40, 11, '#F2F0E8'); B(28, 218, 12, 6, '#FFFFFF')
win(150, 190); d.rectangle([145, 189, 149, 213], fill='#7FB2E6', outline='#41699A'); d.rectangle([171, 189, 175, 213], fill='#7FB2E6', outline='#41699A')
B(178, 219, 28, 14, '#4F86BE'); B(178, 216, 28, 8, '#7DB4E4'); B(196, 213, 10, 6, '#FFFFFF'); B(121, 217, 22, 16, '#C98540'); B(125, 211, 5, 6, '#E0594B'); B(131, 212, 7, 5, '#F2C23C'); B(128, 192, 11, 9, '#FFF6E4'); d.line([130, 198, 133, 194, 136, 198], fill='#5FAE45')
# 1階：台所・居間・玄関
B(28, 278, 38, 17, '#E08E3A'); B(28, 275, 38, 4, '#C6C8D2'); B(33, 270, 11, 6, '#E0633A'); B(50, 263, 12, 5, '#8E93A3'); B(68, 257, 18, 38, '#F4F1EA'); d.line([69, 270, 84, 270], fill=INK); win(34, 247, 22, 12)
win(116, 250, 26, 18); B(100, 282, 34, 13, '#5E9C3A'); B(100, 273, 34, 10, '#7CC04A'); B(144, 285, 28, 3, '#B9743A'); B(147, 288, 3, 7, '#96592A'); B(166, 288, 3, 7, '#96592A'); d.ellipse([154, 281, 160, 285], fill='#FFFFFF', outline=INK)
B(188, 262, 17, 33, '#9A6238'); d.point((201, 279), fill='#F8D848'); B(192, 266, 9, 8, '#9CCBE8')
d.rectangle([140, 244, 152, 248], fill='#FFE9A0', outline=INK)
# ---- へいと電柱 ----
hedge(0, 20, G, 12); hedge(216, 234, G, 12)
def pole(x):
    B(x, 196, 4, G - 196, '#9A948C'); B(x - 9, 204, 22, 3, '#7A746C'); B(x + 5, 212, 6, 9, '#C6C2BC')
pole(238); pole(432); pole(622)
for a, b in ((238, 432), (432, 622), (622, 812)):
    P = [(a + (b - a) * i / 24, 205 + 13 * (1 - (i / 12 - 1) ** 2)) for i in range(25)]; d.line(P, fill='#6A6470')
# ---- 公園 ----
d.rectangle([250, G - 6, 428, G - 1], fill='#EBD9A4')
tree(262, G - 4); tree(416, G - 4, 18, 18, '#74B848', '#F6B4CC'); tree(340, G - 8, 15, 20)
def bar(L, c='#4F7FC0', w=2):
    d.line(L, fill=INK, width=w + 2); d.line(L, fill=c, width=w)
bar([(276, G - 1), (276, G - 27)]); bar([(302, G - 1), (302, G - 27)]); bar([(276, G - 28), (302, G - 28)], '#E4E6EE'); bar([(318, G - 1), (318, G - 19)]); bar([(302, G - 20), (318, G - 20)], '#E4E6EE')
bar([(330, G - 1), (337, G - 44)]); bar([(344, G - 1), (337, G - 44)]); bar([(374, G - 1), (381, G - 44)]); bar([(388, G - 1), (381, G - 44)]); bar([(337, G - 44), (381, G - 44)])
for x in (346, 362):
    d.line([x, G - 42, x, G - 13], fill='#6A6470'); d.line([x + 9, G - 42, x + 9, G - 13], fill='#6A6470'); B(x - 1, G - 14, 12, 4, '#E0594B')
B(396, G - 10, 28, 4, '#C98540'); B(399, G - 7, 3, 7, '#8A5426'); B(418, G - 7, 3, 7, '#8A5426')
# ---- 学校 ----
B(452, 206, 160, 90, '#F7EBD2'); B(448, 202, 168, 6, '#8FA3B8'); B(516, 180, 34, 116, '#FFF6E4'); B(512, 176, 42, 6, '#8FA3B8')
d.ellipse([524, 188, 541, 205], fill='#FFFFFF', outline=INK); d.line([532, 192, 532, 197, 536, 197], fill=INK)
for y in (216, 246):
    for x in (460, 486, 558, 584):
        win(x, y, 20, 16)
win(522, 216, 22, 14); B(521, 262, 24, 34, '#7A5A48'); d.line([533, 262, 533, 295], fill=INK)
tree(464, G - 2, 14, 14); tree(600, G - 2, 14, 14, '#74B848', '#F6B4CC')
for a, b in ((444, 508), (558, 618)):
    B(a, G - 16, b - a, 16, '#D8D2C6'); d.line([a, G - 11, b - 1, G - 11], fill='#BDB6AC')
for x in (506, 552):
    B(x, G - 28, 8, 28, '#C6BFB2'); B(x - 1, G - 31, 10, 4, '#D8D2C6')
# ---- 商店（パン屋・八百屋） ----
def shop(x, w, wall, aw, items, roof):
    B(x, 232, w, 68, wall); B(x - 4, 226, w + 8, 8, roof); win(x + 8, 238, 18, 12); win(x + w - 26, 238, 18, 12)
    B(x + 6, 270, w - 34, 20, '#BFE4F2'); B(x + 6, 284, w - 34, 12, '#B9743A'); B(x + w - 22, 268, 16, 32, '#8A5A34'); B(x + w - 19, 272, 10, 12, '#BFE4F2')
    for i, k in enumerate(range(x + 9, x + w - 32, 7)):
        d.ellipse([k, 279, k + 5, 284], fill=items[i % len(items)], outline=INK)
    n = w // 9
    for i in range(n + 1):
        a, b = x - 3 + (w + 6) * i // (n + 1), x - 3 + (w + 6) * (i + 1) // (n + 1); d.rectangle([a, 256, b, 266], fill=aw if i % 2 else '#FFF6E4')
        d.pieslice([a, 262, b, 270], 0, 180, fill=aw if i % 2 else '#FFF6E4')
    d.line([x - 3, 256, x + w + 2, 256], fill=INK); d.line([x - 3, 256, x - 3, 266], fill=INK); d.line([x + w + 3, 256, x + w + 3, 266], fill=INK)
shop(636, 72, '#F6E3BE', '#E0594B', ('#E8A84A', '#D9804A', '#F2C86A'), '#C98A5A'); shop(718, 72, '#F3EAD6', '#5E9A7A', ('#E0594B', '#7CC04A', '#F2A03C'), '#6A8AA8')
B(655, 212, 34, 15, '#FFF3D0'); [d.ellipse([k, 216, k + 6, 222], fill='#D9904A', outline='#9A5A2A') for k in (659, 668, 677)]
B(737, 212, 34, 15, '#FFF3D0'); [d.ellipse([k, 216, k + 6, 222], fill=c, outline=INK) for k, c in ((741, '#E0594B'), (750, '#7CC04A'), (759, '#F2A03C'))]


def man(who, i, x, y, flip=False):
    a = Image.open(os.path.join(ROOT, 'src/assets/town', f'c_{who}.webp')).convert('RGBA').crop((i % 4 * 32, i // 4 * 32, i % 4 * 32 + 32, i // 4 * 32 + 32))
    a = a.transpose(Image.FLIP_LEFT_RIGHT) if flip else a
    im.paste(a, (x - 16, y - 31), a)


out = os.path.join(ROOT, 'tools/town_guide'); os.makedirs(out, exist_ok=True)
base = im.copy()
man('mom', 14, 56, G - 5); man('dad', 8, 118, G - 7); man('me', 9, 160, F1 - 5)
im.save(out + '/side.png')
im = base.copy()
man('mom', 14, 56, G - 5); man('dad', 8, 118, G - 7); man('me', 0, 306, G + 6); man('hinata', 0, 332, G + 6, True)
im.save(out + '/side_meet.png')
