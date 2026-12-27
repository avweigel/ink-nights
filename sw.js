// Saves the whole app on the phone so it works offline.
// Change VERSION whenever a picture changes, so phones fetch the new ones.
const VERSION='ink-1';
const FILES=['./','manifest.webmanifest','icon-180.png','icon-192.png','icon-512.png','art/bits.webp'];
for(let n=1;n<=31;n++)for(const k of'abc')FILES.push(`art/${n}${k}.webp`);
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(VERSION).then(c=>c.addAll(FILES)))});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith('ink-')&&k!==VERSION).map(k=>caches.delete(k)))).then(()=>clients.claim())));
self.addEventListener('fetch',e=>{
  const u=new URL(e.request.url);if(e.request.method!=='GET')return;
  const keep=r=>{if(r.ok){const c=r.clone();e.waitUntil(caches.open(VERSION).then(x=>x.put(e.request,c)))}return r};
  // The page itself: newest first, saved copy when offline.
  if(e.request.mode==='navigate')e.respondWith(fetch(e.request).then(keep).catch(()=>caches.match('./')));
  // Pictures and fonts: saved copy first.
  else if(u.origin===location.origin||/fonts\.(googleapis|gstatic)\.com$/.test(u.hostname))e.respondWith(caches.match(e.request).then(m=>m||fetch(e.request).then(keep)));
});
