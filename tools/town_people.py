#!/usr/bin/env python3
"""街で使う人物と、会話の顔アイコンを作る。使い方：python3 tools/town_people.py
・人物：1コマ32ドット・16コマ（見下ろしの家と同じ並び）。髪・服の色と形は、既存の立ち絵に合わせて描く → c_*.webp
・顔：既存の挿絵（assets/chara/*/bust_*.webp）を 48×48 ドット・24色にする → f_<人>.webp（表情を横にならべた1枚）"""
import os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import doll_import as D

R = os.path.join(D.ROOT, 'src/assets/')
OUT = R + 'town/'
INK = (58, 34, 24, 255)
hx = lambda c: tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)) + (255,)

# ---- 顔アイコン ----
EX = {'hinata': ['normal', 'happy', 'excited', 'determined', 'surprised', 'angry', 'embarrassed', 'worried', 'sad'], 'me': ['normal', 'happy', 'surprised', 'angry', 'sad', 'worried'], 'mom': ['normal', 'happy', 'surprised', 'sad']}
SRC = {'hinata': 'hinata_child', 'me': 'me_child', 'mom': 'mom'}
F = 48


def face(who, ex):
    im = Image.open(f'{R}chara/{SRC[who]}/bust_{ex}.webp').convert('RGBA')
    n = Image.open(f'{R}chara/{SRC[who]}/bust_normal.webp').convert('RGBA')
    b = D.bbox(n)                      # どの表情も「ふつう」の顔の位置にそろえる（表情が変わっても顔が動かない）
    s = max(b[2] - b[0], (b[3] - b[1]))
    cx = (b[0] + b[2]) // 2
    e = Image.new('RGBA', (s, s))
    e.paste(im.crop((cx - s // 2, b[1], cx - s // 2 + s, b[1] + s)), (0, 0))
    return D.dots(e, F, F, 24)


# ---- 小さな人物（1コマ32ドット。中央16・足もと30）。既存の立ち絵の髪・服の色と形に寄せて描く ----
C = {'k': '#FBD5B5', 'K': '#E9B08E', 'c': '#F6A58E', 'e': '#3A2218', 'm': '#B8574A', 'M': '#E0605A', 'w': '#FFFFFF', 's': '#FFD93B', 'g': '#CFCBD0'}
WHO = {
 'me': dict(tall=0, h='#6E4532', H='#A06E54', top='#7DBBF2', T='#5A97D4', neck='#33406E', leg='#33406E', bare=1, shoe='#E0503F', sock='#FFFFFF', eye=8, head=[
  '......hh.......', '....hhhhhh.h...', '..hhHHhhhhhh...', '.hhHHhhhhhhhhh.', 'hhHhhhhhhhhhhh.', 'hhhhhhhhhhhhhhh', '.hhhhkhhhhkhhh.', '.hhhkkkhkkkkhh.', '.khkkkkkkkkkk..', '.kkkkkkkkkkkk..', '..kkkkkkkkkk...', '...kkkkkkkk....']),
 'hinata': dict(tall=0, h='#E8702E', H='#FFAE6A', top='#FFD042', T='#E0A82A', neck='#E0A82A', leg='#4F7FD0', bare=1, shoe='#E0453A', sock='#FFFFFF', eye=10, head=[
  '.......hhhh......', '..........hh.....', '.........hh......', '.....hhhhhhh.....', '...hhHHhhhhhh....', '..hhHHhhhhhhhs...', '.hhHhhhhhhhsssss.', '.hhhhhhhhhhhsss..', '.hhhkhhhkhhhshs..', '.hhkkkhkkkkhhhh..', '.hhkkkkkkkkkhhh..', 'hhhkkkkkkkkkhhhh.', 'hh.kkkkkkkkkk.hhh', '....kkkkkkkk.....']),
 'mom': dict(tall=1, h='#7C4A30', H='#B47850', top='#F29A3C', T='#CE7A28', neck='#CE7A28', leg='#8A5638', apron='#FFF6DA', shoe='#E08A34', eye=9, head=[
  '........hhhh...', '.......hHhhhh..', '.......hhhhhh..', '....hhhhhhhh...', '..hhHHhhhhhhh..', '.hhHHhhhhhhhhh.', '.hhhhhhkkhhhhh.', '.hhhhkkkkkhhhh.', '.hhkkkkkkkkkhh.', '.hhkkkkkkkkkhh.', '.hhkkkkkkkkkhh.', '..hkkkkkkkkkhh.', '....kkkkkkk.hh.']),
 'dad': dict(tall=1, h='#8C5A46', H='#C08A6A', top='#3D4478', T='#2C3260', neck='#FFF6DA', leg='#8C7F7A', shoe='#6A4234', eye=7, head=[
  '.....hhhhh.....', '...hhHHHhhhh...', '..hHHHhhhhhhh..', '.hhHhhhhhhhhhh.', '.hhhhhhhhhhhhh.', '.hhhhhhkkkkhhh.', '.hhhkkkkkkkkhg.', '.gkkkkkkkkkkkg.', '.gkkkkkkkkkkkg.', '.kkkkkkkkkkkkk.', '..kkkkkkkkkkk..', '...kkkkkkkkk...'])}
KIND = ['walk0', 'walk1', 'walk2', 'happy', 'back0', 'back1', 'back2', 'lie', 'sit', 'floor', 'floorB', 'chairB', 'work0', 'work1', 'workB0', 'workB1']


def small(who, kind):
    W = WHO[who]
    im = Image.new('RGBA', (32, 32))
    d = ImageDraw.Draw(im)
    box = lambda x, y, w, h, c: d.rectangle([x, y, x + w - 1, y + h - 1], fill=hx(c)) if w > 0 and h > 0 else None
    back = 'B' in kind or kind.startswith('back')
    ph = int(kind[-1]) if kind[-1].isdigit() else 0
    LG, BD, bw = (6, 9, 10) if W['tall'] else (4, 7, 8)
    foot, x0 = 30, 16 - bw // 2
    low = {'sit': 0, 'floor': LG - 1, 'floorB': LG - 1, 'chairB': 0}.get(kind, 0)
    by = foot - LG - BD + 1 + low                    # 胴の上の行
    lh = (bw - 2) // 2
    if kind == 'lie':
        by = 31
    else:
        # 足
        def leg(x, up, y=None):
            y = by + BD if y is None else y
            n = LG - up
            box(x, y, lh, n, C['k'] if W.get('bare') else W['leg'])
            box(x, y, lh, 1, W['leg'])
            if W.get('sock'):
                box(x, y + n - 2, lh, 1, W['sock'])
            box(x, y + n - 1, lh + (0 if back else 1), 1, W['shoe'])
        if kind in ('sit',):
            box(x0 + 1, by + BD - 2, bw, 3, W['leg']); box(x0 + 4, by + BD + 1, 3, LG - 2, C['k'] if W.get('bare') else W['leg']); box(x0 + 8, by + BD + 1, 3, LG - 2, C['k'] if W.get('bare') else W['leg'])
            box(x0 + 4, by + BD + LG - 2, 4, 1, W['shoe']); box(x0 + 8, by + BD + LG - 2, 4, 1, W['shoe'])
        elif kind == 'floor':
            box(x0 - 1, by + BD - 1, bw + 1, 2, W['leg']); box(x0 + bw - 1, by + BD - 1, 3, 2, C['k'] if W.get('bare') else W['leg']); box(x0 + bw + 2, by + BD - 2, 2, 3, W['shoe'])
        elif kind == 'floorB':
            box(x0 - 1, by + BD - 1, bw + 2, 2, W['leg'])
        else:
            leg(x0, 2 if ph == 1 and kind[:4] != 'work' else 0); leg(x0 + bw - lh, 2 if ph == 2 else 0)
        # 胴
        box(x0, by, bw, BD, W['top']); box(x0 + bw - 2, by, 2, BD, W['T'])
        if not back:
            box(13, by, 6, 1, W['neck'])
            if who == 'dad':
                box(14, by + 1, 4, 2, W['neck']); box(15, by + 3, 2, 1, W['neck'])
        if W.get('apron'):
            if back:
                box(x0, by + 5, bw, 1, W['apron']); box(14, by + 6, 1, 2, W['apron']); box(17, by + 6, 1, 2, W['apron'])
            else:
                box(x0 + 2, by + 2, bw - 4, BD, W['apron']); box(x0 + bw - 3, by + 4, 1, BD - 2, '#E6D6B0')
        # うで
        def arm(x, y, n):
            box(x, y, 2, n, W['top'] if n > 3 or not W.get('bare') else W['top']); box(x, y + 2 if W.get('bare') or who == 'mom' else y + n - 1, 2, n - 2 if W.get('bare') or who == 'mom' else 2, C['k'])
        n = BD - 1
        if kind == 'happy':
            for x in (x0 - 5, x0 + bw + 3):
                box(x, by - 9, 2, 6, C['k']); box(x, by - 4, 2, 4, W['top'])
            box(x0 - 3, by, bw + 6, 2, W['top'])
        elif kind.startswith('workB'):
            arm(x0 - 2, by + 1, n - 1); box(x0 + bw, by - 1 + ph, 2, 4, W['top']); box(x0 + bw + 1, by - 2 + ph, 2, 2, C['k'])
        elif kind.startswith('work'):
            box(x0 - 1, by + 1, 2, 3, W['T']); box(x0 + 1, by + 3 + ph, 4, 2, C['k']); box(x0 + bw - 1, by + 1, 2, 3, W['T']); box(x0 + bw - 2 + ph, by + 4 - ph, 3, 2, C['k'])
        else:
            a, b = (0, 0) if ph == 0 else (-1, 1) if ph == 1 else (1, -1)
            arm(x0 - 2, by + 1 + max(0, a), n - abs(a)); arm(x0 + bw, by + 1 + max(0, b), n - abs(b))
    # 頭
    hd = W['head']
    hw, hh = len(hd[0]), len(hd)
    X, Y = 16 - hw // 2, by - hh + (1 if back or kind == 'lie' else 0)
    if ph and kind[:4] in ('walk', 'back'):
        Y += 0
    for j, row in enumerate(hd):
        for i, ch in enumerate(row):
            if ch == '.':
                continue
            if back and ch in 'ksg' and not (ch == 'g' and i in (1, 13)):
                if j >= hh - 1:
                    continue
                ch = 'h'
            im.putpixel((X + i, Y + j), hx({'h': W['h'], 'H': W['H']}.get(ch) or C[ch]))
    if back:
        dk = D.hx(W['h']) if hasattr(D, 'hx') else hx(W['h'])
        dk = tuple(v * 3 // 4 for v in dk[:3]) + (255,)
        for i, j in ((5, hh - 5), (5, hh - 4), (8, hh - 6), (8, hh - 5), (8, hh - 4), (11, hh - 5), (11, hh - 4), *((k, hh - 2) for k in range(3, hw - 3))):
            im.putpixel((X + i, Y + j), dk)
    else:
        y, f = Y + W['eye'], X + hw // 2 + (0 if hw == 15 else -1)     # f：顔のまん中（少し右を向く）
        L, Rr = f - 2, f + 3
        E = hx(C['e'])
        if kind == 'happy' or kind == 'lie':
            up = kind == 'happy'
            for x in (L, Rr):
                for q in (-1, 0, 1):
                    im.putpixel((x + q, y + (1 if (q == 0) != up else 0)), E)
        else:
            for x in (L, Rr):
                im.putpixel((x, y), E); im.putpixel((x, y + 1), E)
        for x in (L - 1, Rr + 1):
            im.putpixel((x, y + 2), hx(C['c']))
        if kind == 'happy':
            for q in (0, 1):
                im.putpixel((f + q, y + 2), hx(C['m'])); im.putpixel((f + q, y + 3), hx(C['M']))
        else:
            for q in (0, 1):
                im.putpixel((f + q, y + 3 if hh - W['eye'] > 3 else y + 2), hx(C['m']))
    # 外側に1ドットの輪郭
    a, o = im.load(), Image.new('RGBA', (32, 32))
    q = o.load()
    for y in range(32):
        for x in range(32):
            if a[x, y][3]:
                q[x, y] = a[x, y]
            elif any(0 <= x + i < 32 and 0 <= y + j < 32 and a[x + i, y + j][3] for i, j in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                q[x, y] = INK
    # 頭と胴の境目
    if kind != 'lie':
        for x in range(x0, x0 + bw):
            if not back and 0 <= by < 32 and q[x, by][3]:
                q[x, by] = tuple(v * 4 // 5 for v in q[x, by][:3]) + (255,)
    return o


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for who, L in EX.items():
        o = Image.new('RGBA', (F * len(L), F))
        for i, e in enumerate(L):
            o.paste(face(who, e), (i * F, 0))
        o.save(f'{OUT}f_{who}.webp', 'WEBP', lossless=True)
    for who in WHO:
        o = Image.new('RGBA', (128, 128))
        for i, k in enumerate(KIND):
            o.paste(small(who, k), (i % 4 * 32, i // 4 * 32))
        o.save(f'{OUT}c_{who}.webp', 'WEBP', lossless=True)
