"""街の試作を、本編とは別のフォルダに置ける形に書き出す（2026-12-24）。

使い方:  python3 tools/build_site.py のあとで  python3 tools/build_trial.py <書き出し先>
         （公開するのは main の docs/r/machi/。URL：https://jinseiquest.github.io/jinsei-quest/r/machi/）

- 置き場所が r/ の下なのは、本編の sw.js が /r/ を素通しにするため（本編を保存ずみの端末でも、本編の画面が代わりに出ない）
- 保存データは、名前の頭に「machi:」を付けて本編と分ける（同じサイトなので、分けないとセーブが混ざる）
- 本編からはリンクしない。検索にも載せない（noindex）。ホーム画面への追加とオフライン保存は付けない（いつも最新の試作が開くように）
"""
import os, re, shutil, sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(REPO, 'docs')
OUT = os.path.abspath(sys.argv[1])
if os.path.basename(OUT) != 'machi':
    raise SystemExit('書き出し先は …/r/machi にする')

def once(t, a, b):
    if t.count(a) != 1:
        raise SystemExit(f'置きかえる場所が {t.count(a)} か所：{a[:60]}')
    return t.replace(a, b)

t = open(os.path.join(SRC, 'index.html'), encoding='utf-8').read()
SHIM = '''<meta name="robots" content="noindex,nofollow">
<script>
/* 試作：保存データの名前を、本編と分ける。分けられないときは、本編のセーブを守るため始めない */
(()=>{const P='machi:';let R=null;try{R=window.localStorage}catch(e){return}   /* 保存が使えない端末は、本編と同じ扱い */
  const ks=()=>Object.keys(R).filter(k=>k.startsWith(P)),L={getItem:k=>R.getItem(P+k),setItem:(k,v)=>R.setItem(P+k,v),removeItem:k=>R.removeItem(P+k),key:i=>{const k=ks()[i];return k==null?null:k.slice(P.length)},clear:()=>ks().forEach(k=>R.removeItem(k)),get length(){return ks().length}};
  try{Object.defineProperty(window,'localStorage',{value:L,configurable:false})}catch(e){}
  if(window.localStorage!==L){document.write('<p style="padding:24px;font-size:16px">この端末では、試作を開けませんでした。</p>');window.stop();throw new Error('machi: storage')}
  try{if(L.getItem('jq-town')==null)L.setItem('jq-town','1')}catch(e){}})();
</script>
'''
t = once(t, '<meta charset="utf-8">\n<meta name="viewport"', '<meta charset="utf-8">\n' + SHIM + '<meta name="viewport"')
t = once(t, '<title>じんせいクエスト</title>', '<title>じんせいクエスト（試作）</title>')
t = once(t, '<link rel="manifest" href="manifest.webmanifest">\n', '')
t = once(t, '<meta name="apple-mobile-web-app-capable" content="yes">\n<meta name="mobile-web-app-capable" content="yes">\n', '')
t, n = re.subn(r"if\('serviceWorker' in navigator.*?\n", '', t)
if n != 1 or 'sw.js' in t:
    raise SystemExit('Service Worker の登録を外せない')

if os.path.isdir(OUT):
    if not os.path.exists(os.path.join(OUT, '.trial')):
        raise SystemExit('試作のフォルダではないので、消さずに止めた：' + OUT)
    shutil.rmtree(OUT)
os.makedirs(OUT)
open(os.path.join(OUT, '.trial'), 'w').close()
open(os.path.join(OUT, 'index.html'), 'w', encoding='utf-8').write(t)
for d in ('assets', 'icons', 'guide'):
    shutil.copytree(os.path.join(SRC, d), os.path.join(OUT, d))
shutil.copy2(os.path.join(SRC, 'thumb.jpg'), OUT)
g = os.path.join(OUT, 'guide/index.html')
h = open(g, encoding='utf-8').read()
open(g, 'w', encoding='utf-8').write(h.replace('<head>', '<head><meta name="robots" content="noindex,nofollow">', 1) if '<head>' in h else '<meta name="robots" content="noindex,nofollow">\n' + h)
tot = sum(os.path.getsize(os.path.join(dp, f)) for dp, _, fs in os.walk(OUT) for f in fs)
print(f'試作：{OUT} {sum(len(fs) for _, _, fs in os.walk(OUT))} files, {tot/1e6:.1f} MB')
