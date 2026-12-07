/* Veikimas be interneto. Puslapiai: pirmiausia iš tinklo, kai nėra – iš atminties. */
const C="uzd-v45";
const PRE=["./", "index.html", "tevams.html", "privatumas.html", "manifest.webmanifest", "assets/site.js?v=45", "assets/core.js?v=45", "assets/engine.js?v=45", "assets/engine.css?v=45", "assets/qrcode.js", "assets/icon-192.png", "assets/favicon-32.png", "assets/fonts/nunito-latin-wght-normal.woff2", "assets/fonts/nunito-latin-ext-wght-normal.woff2", "5-klase/istorija.html", "5-klase/fonetika.html", "5-klase/matematika.html", "5-klase/gamta.html", "5-klase/anglu.html", "5-klase/anglu1.html", "5-klase/tikyba.html", "5-klase/data/istorija.js", "5-klase/data/fonetika.js", "5-klase/data/matematika.js", "5-klase/data/gamta.js", "5-klase/data/anglu.js", "5-klase/data/anglu1.js", "5-klase/data/tikyba.js"];
self.addEventListener("install",e=>{e.waitUntil(caches.open(C).then(c=>Promise.all(PRE.map(u=>c.add(u).catch(()=>{})))).then(()=>self.skipWaiting()))});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==C&&k.startsWith(C.split("-")[0])).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener("fetch",e=>{const r=e.request;if(r.method!=="GET")return;
  const u=new URL(r.url);if(u.origin!==location.origin||!u.pathname.startsWith(new URL(self.registration.scope).pathname))return;
  e.respondWith(fetch(r).then(res=>{if(res.ok){const cp=res.clone();caches.open(C).then(c=>c.put(r,cp))}return res}).catch(()=>caches.match(r).then(m=>m||caches.match(r,{ignoreSearch:true}))));});
