/* じんせいクエスト service worker bb6bc81a4b */
const CACHE='jq-bb6bc81a4b';
const CORE=["./", "index.html", "manifest.webmanifest", "icons/icon-192.png", "assets/title/title_tall.webp", "assets/title/title_logo.webp"];
self.addEventListener('install',e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(CORE)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{
  const r=e.request;if(r.method!=='GET'||new URL(r.url).origin!==location.origin)return;
  if(r.mode==='navigate'||r.url.endsWith('/index.html')){
    /* ページ本体は新しい版を優先、つながらないときは保存した版 */
    e.respondWith(fetch(r).then(res=>{const cp=res.clone();caches.open(CACHE).then(c=>c.put(r,cp));return res}).catch(()=>caches.match(r).then(x=>x||caches.match('index.html'))));return}
  /* 画像・音は一度読んだら保存して使う */
  e.respondWith(caches.match(r).then(x=>x||fetch(r).then(res=>{if(res.ok){const cp=res.clone();caches.open(CACHE).then(c=>c.put(r,cp))}return res})));
});
