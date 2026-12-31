/* じんせいクエスト service worker 2e322cde5f */
const CACHE='jq-2e322cde5f';
const CORE=["./", "index.html", "manifest.webmanifest", "icons/icon-192.png", "assets/title/title_portrait.webp", "assets/title/title_portrait_f.webp", "assets/title/title_logo.webp"];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(CORE)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{
  const r=e.request,u=new URL(r.url);if(r.method!=='GET'||u.origin!==location.origin)return;
  /* 短いリンク（/r/xxxx）とサーバーの処理（/api/）は、そのままサーバーへ */
  if(/\/(r|api)\//.test(u.pathname))return;
  /* 攻略ガイドは常にネットの最新版（つながらないときだけ保存した版） */
  if(/\/guide\//.test(u.pathname)){e.respondWith(fetch(r,{cache:'no-store'}).then(res=>{if(res.ok){const cp=res.clone();caches.open(CACHE).then(c=>c.put(r,cp))}return res}).catch(()=>caches.match(r)));return}
  if(r.mode==='navigate'||r.url.endsWith('/index.html')){
    /* ページ本体は新しい版を優先。ただし1.2秒で取れなければ保存した版ですぐ表示し、裏で最新版を保存する */
    const net=fetch(r).then(res=>{const cp=res.clone();caches.open(CACHE).then(c=>c.put(r,cp));return res});
    e.respondWith(caches.match(r).then(x=>x||(/\/guide\//.test(u.pathname)?null:caches.match('index.html'))).then(cached=>{
      if(!cached)return net;
      return Promise.race([net.catch(()=>cached),new Promise(ok=>setTimeout(()=>ok(cached),1200))])}));return}
  /* 画像・音は一度読んだら保存して使う */
  e.respondWith(caches.match(r).then(x=>x||fetch(r).then(res=>{if(res.ok){const cp=res.clone();caches.open(CACHE).then(c=>c.put(r,cp))}return res})));
});
