// Saves the whole app on the phone so it works offline.
// Change VERSION whenever a picture or font changes, so phones fetch the new ones.
const VERSION='ink-15';
const CODE=['./','app.css','geo.js','data.js','app.js','sync.js','vendor/supabase.js'];
const FILES=[...CODE,'manifest.webmanifest','icon-180.png','icon-192.png','icon-512.png','art/bits3.webp','art/bits-b1.webp','art/bits-c1.webp','art/bits-d2.webp','art/squirrel.webp',...['almendra','almendra-ext','sans-400','sans-700','sans-ext-400','sans-ext-700'].map(f=>`fonts/${f}.woff2`)];
for(const n of[4,13,17,26,28,44,45,46,47,48,52,53,54])FILES.push(`art/${n}l.webp`);
for(let n=1;n<=56;n++){for(const k of'abc')FILES.push(`art/${n}${k}.webp`);FILES.push(`t/${n}b.webp`,`t/${n}c.webp`)}
for(const n of[1,2,4,5,7,9,12,14,16,20,21])FILES.push(`art/${n}p.webp`,`t/${n}p.webp`);
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(VERSION).then(c=>c.addAll(FILES)))});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith('ink-')&&k!==VERSION).map(k=>caches.delete(k)))).then(()=>clients.claim())));
self.addEventListener('fetch',e=>{
  const u=new URL(e.request.url);if(e.request.method!=='GET'||u.origin!==location.origin)return;
  const page=e.request.mode==='navigate',key=page?'./':e.request;
  const keep=r=>{if(r.ok){const c=r.clone();e.waitUntil(caches.open(VERSION).then(x=>x.put(key,c)))}return r};
  // Page and code: newest first, saved copy when offline. Pictures and fonts: saved copy first.
  if(page||/\.(css|js)$/.test(u.pathname))e.respondWith(fetch(e.request).then(keep).catch(()=>caches.match(key)));
  else e.respondWith(caches.match(e.request).then(m=>m||fetch(e.request).then(keep)));
});
