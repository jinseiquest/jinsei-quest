"""じんせいクエストを、自分のサイト（GitHub Pages / Netlify など）に置ける形に書き出す。

使い方:  python3 tools/build_site.py
入力:    src/    （ゲーム本体。src/index.html と src/assets/）
出力先:  docs/   （GitHub Pages がこのフォルダを公開する）

- index.html をふつうのHTML文書として包み直し、ホーム画面に追加できる設定（PWA）を足す
- ゲームが実際に使う画像・音だけをコピーする
- 一度開けば電波がなくても遊べるよう、Service Worker（sw.js）を置く
"""
import json, os, re, shutil, hashlib
from PIL import Image

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.join(REPO, 'src')
OUT = os.path.join(REPO, 'docs')
src = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()

# ---------- assets the game actually uses ----------
files = set()
m = re.search(r'const CHARA_ASSETS=(\{.*?\});\n', src)
for vid, v in json.loads(m.group(1)).items():
    for kind in ('bust', 'full', 'icon'):
        # 全身(full)はホーム画面の主人公だけが使う。ほかのキャラの全身画像は書き出さない
        if kind == 'full' and not vid.startswith(('me_', 'mf_')):
            continue
        for p in (v.get(kind) or {}).values():
            files.add('assets/chara/' + p)
# 部屋着の全身絵（room_<表情>.webp）と、部屋に置く物・人影の本番素材（assets/home/）
for v in os.listdir(os.path.join(ROOT, 'assets/chara')):
    if v.startswith(('me_', 'mf_')):
        files.update(f'assets/chara/{v}/{f}' for f in os.listdir(os.path.join(ROOT, 'assets/chara', v)) if f.startswith('room_'))
os.makedirs(os.path.join(ROOT, 'assets/home'), exist_ok=True)
files.update('assets/font/' + f for f in os.listdir(os.path.join(ROOT, 'assets/font')))   # 街の画面の文字（M PLUS Rounded 1c・OFL）
os.makedirs(os.path.join(ROOT, 'assets/doll'), exist_ok=True)   # 見下ろしの家（届いたら入る）
for d in ('home', 'doll', 'proto', 'bg', 'audio', 'title', 'shop'):
    for f in os.listdir(os.path.join(ROOT, 'assets', d)):
        files.add(f'assets/{d}/{f}')
files.add('thumb.jpg')

# docs/ 直下の .md（素材制作基準など、開発用の文書）は作り直しても残す
keep_md = {}
if os.path.isdir(OUT):
    for f in os.listdir(OUT):
        if f.endswith('.md') and os.path.isfile(os.path.join(OUT, f)):
            with open(os.path.join(OUT, f), 'rb') as fh:
                keep_md[f] = fh.read()
    keep_r = os.path.join(REPO, '.keep_r')   # docs/r/ は試作の置き場所（本編とは別に置いたもの）。作り直しても残す
    if os.path.isdir(os.path.join(OUT, 'r')):
        shutil.move(os.path.join(OUT, 'r'), keep_r)
    shutil.rmtree(OUT)
os.makedirs(OUT)
for f, data in keep_md.items():
    with open(os.path.join(OUT, f), 'wb') as fh:
        fh.write(data)
for f in sorted(files):
    s = os.path.join(ROOT, f)
    if not os.path.exists(s):
        raise SystemExit('missing asset: ' + f)
    os.makedirs(os.path.dirname(os.path.join(OUT, f)), exist_ok=True)
    shutil.copy2(s, os.path.join(OUT, f))

# ---------- 攻略ガイド（node tools/build_guide.js で src/guide/ を作ってから） ----------
if os.path.isdir(os.path.join(ROOT, 'guide')):
    shutil.copytree(os.path.join(ROOT, 'guide'), os.path.join(OUT, 'guide'))

# ---------- app icons (from the title art) ----------
art = Image.open(os.path.join(ROOT, 'assets/title/title_tall.webp')).convert('RGB')
W, H = art.size
s = int(W * .40); cy = int(H * .42)   # 主人公の顔を中心にした正方形
sq = art.crop((W // 2 - s // 2, cy - s // 2, W // 2 + s // 2, cy + s // 2))
os.makedirs(os.path.join(OUT, 'icons'), exist_ok=True)
for n in (180, 192, 512):
    sq.resize((n, n), Image.LANCZOS).save(os.path.join(OUT, f'icons/icon-{n}.png'))

# ---------- web app manifest ----------
json.dump({
    'name': 'じんせいクエスト〜お金と幸せをめぐる冒険〜',
    'short_name': 'じんせいクエスト',
    'start_url': './', 'scope': './', 'display': 'standalone', 'orientation': 'portrait',
    'background_color': '#13282b', 'theme_color': '#1f4a4f', 'lang': 'ja',
    'icons': [{'src': 'icons/icon-192.png', 'sizes': '192x192', 'type': 'image/png'},
              {'src': 'icons/icon-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any'}],
}, open(os.path.join(OUT, 'manifest.webmanifest'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)

# ---------- index.html wrapped as a full document ----------
head = '''<!doctype html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#1f4a4f">
<meta name="description" content="生まれる家も才能も寿命もランダム。お金としあわせをめぐる、人生育成シミュレーションRPG。">
<meta property="og:title" content="じんせいクエスト〜お金と幸せをめぐる冒険〜">
<meta property="og:description" content="生まれる家も才能も寿命もランダム。お金としあわせをめぐる、人生育成シミュレーションRPG。">
<meta property="og:image" content="thumb.jpg">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icons/icon-192.png">
<link rel="apple-touch-icon" href="icons/icon-180.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="じんせいクエスト">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<style>html,body{touch-action:manipulation}body{margin:0;font:14px system-ui,sans-serif}img{max-width:100%}[hidden]{display:none!important}</style>
</head>
<body>
'''
tail = '''
<script>
/* 保存データを消さないようブラウザに頼む／オフラインで遊べるようにする */
try{navigator.storage&&navigator.storage.persist&&navigator.storage.persist()}catch(e){}
if('serviceWorker' in navigator&&location.protocol==='https:')addEventListener('load',()=>navigator.serviceWorker.register('sw.js').catch(()=>{}));
</script>
</body>
</html>
'''
body = src.replace('<link rel="artifact-thumbnail" href="thumb.jpg">\n', '').replace('<meta name="claude:viewport-fit-sides" content="cover">\n', '')
html = head + body + tail
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(html)

# ---------- service worker (cache version changes with every build) ----------
# キャッシュの版：ページ本体だけでなく、画像・音などの中身も含めて計算する（画像だけ差し替えたときも、遊ぶ人の端末で新しい画像に切り替わるように）
_h = hashlib.sha1(html.encode('utf-8'))
for _root, _dirs, _files in sorted(os.walk(OUT)):
    _dirs.sort()
    for _f in sorted(_files):
        _p = os.path.join(_root, _f)
        if os.path.relpath(_p, OUT) in ('index.html', 'sw.js'):
            continue
        _h.update(os.path.relpath(_p, OUT).encode('utf-8'))
        _h.update(open(_p, 'rb').read())
ver = _h.hexdigest()[:10]
core = ['./', 'index.html', 'manifest.webmanifest', 'icons/icon-192.png', 'assets/title/title_portrait.webp', 'assets/title/title_portrait_f.webp', 'assets/title/title_logo.webp']
open(os.path.join(OUT, 'sw.js'), 'w', encoding='utf-8').write(f'''/* じんせいクエスト service worker {ver} */
const CACHE='jq-{ver}';
const CORE={json.dumps(core)};
self.addEventListener('install',e=>{{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(CORE)).then(()=>self.skipWaiting()))}});
self.addEventListener('activate',e=>{{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))}});
self.addEventListener('fetch',e=>{{
  const r=e.request,u=new URL(r.url);if(r.method!=='GET'||u.origin!==location.origin)return;
  /* 短いリンク（/r/xxxx）とサーバーの処理（/api/）は、そのままサーバーへ */
  if(/\/(r|api)\//.test(u.pathname))return;
  /* 攻略ガイドは常にネットの最新版（つながらないときだけ保存した版） */
  if(/\/guide\//.test(u.pathname)){{e.respondWith(fetch(r,{{cache:'no-store'}}).then(res=>{{if(res.ok){{const cp=res.clone();caches.open(CACHE).then(c=>c.put(r,cp))}}return res}}).catch(()=>caches.match(r)));return}}
  if(r.mode==='navigate'||r.url.endsWith('/index.html')){{
    /* ページ本体は新しい版を優先。ただし1.2秒で取れなければ保存した版ですぐ表示し、裏で最新版を保存する */
    const net=fetch(r).then(res=>{{const cp=res.clone();caches.open(CACHE).then(c=>c.put(r,cp));return res}});
    e.respondWith(caches.match(r).then(x=>x||(/\/guide\//.test(u.pathname)?null:caches.match('index.html'))).then(cached=>{{
      if(!cached)return net;
      return Promise.race([net.catch(()=>cached),new Promise(ok=>setTimeout(()=>ok(cached),1200))])}}));return}}
  /* 画像・音は一度読んだら保存して使う */
  e.respondWith(caches.match(r).then(x=>x||fetch(r).then(res=>{{if(res.ok){{const cp=res.clone();caches.open(CACHE).then(c=>c.put(r,cp))}}return res}})));
}});
''')
if os.path.isdir(os.path.join(REPO, '.keep_r')):   # 版の計算が終わってから戻す（試作を置きかえても、本編の版は変わらない）
    shutil.move(os.path.join(REPO, '.keep_r'), os.path.join(OUT, 'r'))
# GitHub Pages: serve files as-is
open(os.path.join(OUT, '.nojekyll'), 'w').close()

tot = sum(os.path.getsize(os.path.join(dp, f)) for dp, _, fs in os.walk(OUT) for f in fs)
print(f'docs/ written: {sum(len(fs) for _, _, fs in os.walk(OUT))} files, {tot/1e6:.1f} MB, cache {ver}')
