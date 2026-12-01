/* 前のURLに残っている古い service worker を置き換えて片付ける（保存した古いページを出さないように）。
   データ（localStorage）には触れない。 */
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>{e.waitUntil(
  caches.keys().then(ks=>Promise.all(ks.map(k=>caches.delete(k))))
    .then(()=>self.registration.unregister())
    .then(()=>self.clients.matchAll({type:'window'}))
    .then(cs=>cs.forEach(c=>c.navigate(c.url).catch(()=>{}))))});
