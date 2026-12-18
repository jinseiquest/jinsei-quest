#!/usr/bin/env python3
"""素材の検品（docs/素材制作基準.md のサイズ基準）。
使い方:
  python3 tools/check_assets.py <フォルダ> [...]   … 取り込み前の素材を検品（下のフォルダもすべて見る）
  python3 tools/check_assets.py                     … src/assets/chara と src/assets/bg の現状を検品
基準:
  bust 512×512・icon 192×192：絵の高さ＝88%、上の余白＝12%、横は中央（許容 ±1%、横の中心は ±3%）
  bg_*.webp：720×960
  表情ごとの体の大きさ：本体（いちばん大きいかたまり。！や汗のマークを除く）の高さを、同じキャラの normal と比べて 3ポイント以内
    （normal が同じフォルダになければ src/assets/chara の同名フォルダの normal と比べる）
  服装差分の頭の幅：フォルダ名が「<本体フォルダ>_<服装>」（例 me_adult_shop・dad_middle_farm・me_univ_doctor）のとき、
    本体の頭部の最大幅（キャンバス比）を、本体フォルダの同じファイル（なければ normal）と比べて 4ポイント以内
    （3ポイント＋測り方の誤差。全体の高さ88%が合っていても、頭だけ小さく描かれて頭身がずれるのを拾う）
  頭の縦・あご位置（bust_normal で測る。表情で口の形が変わるため）：
    あご位置＝顔の肌のいちばん下（キャンバス比）。主人公（成人・中年）の 78〜79% ±4ポイント（74〜83%）
    頭の縦＝あご位置－絵の上端。主人公の 67〜68% ±4ポイント（63〜72%）
    （どちらも測り方の誤差 0.5 ポイントを足して判定。2人並ぶ会話画面で顔の大きさがそろうように）
    子ども（フォルダ名が *_child）は頭が大きめなのが自然なので測らない。
    眼鏡・帽子・首元などで自動の測定が外れるキャラは、CHIN_MANUAL（目視で測った値）か CHIN_SKIP（目視で確認済み）に書く
"""
import os, sys
from PIL import Image

TOL, TOL_X = 1.0, 3.0
TOL_BODY = 3.5   # 3ポイント＋測り方の誤差（256px に縮めて測るため）
TOL_HEAD = 4.0   # 頭の幅：3ポイント＋測り方の誤差
AGE_WORDS = {'child', 'teen', 'univ', 'adult', 'middle', 'elder', 'veteran'}   # 年代の違い（服装差分ではない）
_body_cache = {}
_head_cache = {}
CHIN_LO, CHIN_HI = 74.0 - .5, 83.0 + .5
HEADV_LO, HEADV_HI = 63.0 - .5, 72.0 + .5
# あご位置（%）を目視で測った値：首の肌が顔とつながっていて、自動では首の下まで測ってしまう
CHIN_MANUAL = {'saori': 78.8, 'saori_elder': 78.8, 'saori_middle': 78.8, 'mom': 81.0}
# 目視で確認済みのため測らない（開発者の確認：サングラス・眼鏡などで自動の測定が外れる／サイズは変えない）
CHIN_SKIP = {'kamo', 'teacher_kuroki', 'teacher_shirakawa'}
_chin_cache = {}


def _is_skin(r, g, b, a):
    return a > 200 and r > 165 and r >= g and g >= b - 5 and 18 < r - b < 150 and r - g < 75


def chin_of(path):
    """顔のあご位置と、絵の上端（どちらもキャンバス比 %）。
    肌色のかたまりのうち、中央にあって幅と高さのあるもの（顔）の、いちばん下をあごとみなす。
    眼鏡で顔が上下に分かれても、下の部分（ほお〜あご）の下端を取る"""
    if path in _chin_cache:
        return _chin_cache[path]
    N = 256
    im = Image.open(path).convert('RGBA').resize((N, N), Image.BOX)
    px = im.load()
    sk = [[_is_skin(*px[x, y]) for x in range(N)] for y in range(N)]
    top = next((y for y in range(N) if any(px[x, y][3] > 20 for x in range(N))), 0)
    seen = [[False] * N for _ in range(N)]
    best = None
    for y0 in range(N):
        for x0 in range(N):
            if not sk[y0][x0] or seen[y0][x0]:
                continue
            st, cnt = [(x0, y0)], 0
            ya = yb = y0
            xa = xb = x0
            seen[y0][x0] = True
            while st:
                x, y = st.pop()
                cnt += 1
                ya, yb, xa, xb = min(ya, y), max(yb, y), min(xa, x), max(xb, x)
                for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if 0 <= nx < N and 0 <= ny < N and sk[ny][nx] and not seen[ny][nx]:
                        seen[ny][nx] = True
                        st.append((nx, ny))
            if cnt < N * N * .004 or abs((xa + xb + 1) / 2 - N / 2) > N * .15 or ya > N * .75:
                continue
            if xb - xa + 1 < N * .24 or yb - ya + 1 < N * .12:
                continue
            if best is None or yb > best:
                best = yb
    r = None if best is None else ((best + 1) / N * 100, top / N * 100)
    _chin_cache[path] = r
    return r


def body_h(path):
    """本体（いちばん大きいかたまり）の高さ（%）。マークや汗などの離れた部品は除く"""
    if path in _body_cache:
        return _body_cache[path]
    N = 256
    a = Image.open(path).convert('RGBA').split()[3].resize((N, N), Image.NEAREST)
    px = a.load()
    on = [[px[x, y] > 128 for x in range(N)] for y in range(N)]
    seen = [[False] * N for _ in range(N)]
    best = (0, 0)
    for y0 in range(N):
        for x0 in range(N):
            if not on[y0][x0] or seen[y0][x0]:
                continue
            st, cnt, ya, yb = [(x0, y0)], 0, y0, y0
            seen[y0][x0] = True
            while st:
                x, y = st.pop()
                cnt += 1
                ya, yb = min(ya, y), max(yb, y)
                for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if 0 <= nx < N and 0 <= ny < N and on[ny][nx] and not seen[ny][nx]:
                        seen[ny][nx] = True
                        st.append((nx, ny))
            if cnt > best[0]:
                best = (cnt, (yb - ya + 1) / N * 100)
    _body_cache[path] = best[1]
    return best[1]


def _body_rows(path, N=256):
    """本体（いちばん大きいかたまり）の、行ごとの左端・右端"""
    a = Image.open(path).convert('RGBA').split()[3].resize((N, N), Image.NEAREST)
    px = a.load()
    on = [[px[x, y] > 128 for x in range(N)] for y in range(N)]
    seen = [[False] * N for _ in range(N)]
    best = []
    for y0 in range(N):
        for x0 in range(N):
            if not on[y0][x0] or seen[y0][x0]:
                continue
            st, pts = [(x0, y0)], []
            seen[y0][x0] = True
            while st:
                x, y = st.pop()
                pts.append((x, y))
                for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if 0 <= nx < N and 0 <= ny < N and on[ny][nx] and not seen[ny][nx]:
                        seen[ny][nx] = True
                        st.append((nx, ny))
            if len(pts) > len(best):
                best = pts
    rows = {}
    for x, y in best:
        a0, b0 = rows.get(y, (x, x))
        rows[y] = (min(a0, x), max(b0, x))
    return rows, N


def head_w(path):
    """頭部の最大幅（キャンバス比 %）。本体の高さの 35〜80% でいちばん幅が狭い行を首とみなし、それより上の最大幅を測る"""
    if path in _head_cache:
        return _head_cache[path]
    rows, N = _body_rows(path)
    if not rows:
        _head_cache[path] = 0
        return 0
    ys = sorted(rows)
    top, H = ys[0], ys[-1] - ys[0] + 1
    w = {y: rows[y][1] - rows[y][0] + 1 for y in ys}
    cand = [y for y in ys if top + H * .35 <= y <= top + H * .8] or ys
    neck = min(cand, key=lambda y: (w[y], y))
    above = [w[y] for y in ys if y < neck] or list(w.values())
    _head_cache[path] = max(above) / N * 100
    return _head_cache[path]


def base_of(path):
    """服装差分なら、本体フォルダの同じファイル（なければ normal）を返す"""
    d, f = os.path.split(path)
    name = os.path.basename(d)
    if '_' not in name:
        return None
    stem, suf = name.rsplit('_', 1)
    if suf in AGE_WORDS:
        return None
    for root in (os.path.dirname(d), 'src/assets/chara'):
        bd = os.path.join(root, stem)
        if os.path.isdir(bd):
            for c in (f, f.split('_')[0] + '_normal' + os.path.splitext(f)[1]):
                if os.path.exists(os.path.join(bd, c)):
                    return os.path.join(bd, c)
    return None


def normal_of(path):
    d, f = os.path.split(path)
    nf = f.split('_')[0] + '_normal' + os.path.splitext(f)[1]
    for c in (os.path.join(d, nf), os.path.join('src/assets/chara', os.path.basename(d), nf)):
        if os.path.exists(c):
            return c
    return None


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
    if '_normal' not in f:
        nm = normal_of(path)
        if nm:
            bh, nh = body_h(path), body_h(nm)
            if abs(bh - nh) > TOL_BODY:
                ng.append(f'本体の高さ {bh:.0f}%（normal {nh:.0f}%）')
    if kind == 'bust' and '_normal' in f:
        name = os.path.basename(os.path.dirname(path))
        if not name.endswith('_child') and name not in CHIN_SKIP:
            r = chin_of(path)
            if name in CHIN_MANUAL:
                r = (CHIN_MANUAL[name], r[1] if r else 12.0)
            if not r:
                ng.append('顔（あご）を測れない')
            else:
                chin, tp2 = r
                hv = chin - tp2
                if not CHIN_LO <= chin <= CHIN_HI:
                    ng.append(f'あご位置 {chin:.0f}%（基準 74〜83%）')
                if not HEADV_LO <= hv <= HEADV_HI:
                    ng.append(f'頭の縦 {hv:.0f}%（基準 63〜72%）')
    bp = base_of(path)
    if bp:
        hw, bw = head_w(path), head_w(bp)
        if abs(hw - bw) > TOL_HEAD:
            ng.append(f'頭の幅 {hw:.0f}%（本体版 {os.path.basename(os.path.dirname(bp))} {bw:.0f}%）')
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
