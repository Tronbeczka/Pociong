// Przejazd – alert kolejowy: service worker (Wersja 214 – aplikacja na ekranie głównym).
// • Strona aplikacji (index.html): najpierw z sieci, z zapytaniem o nowszą wersję – po każdej aktualizacji od razu nowa wersja; bez sieci (albo gdy sieć
//   nie odpowiada przez 4 s, a w telefonie jest zapisana kopia) – z pamięci telefonu.
// • Ikony i opis aplikacji: tak samo. Biblioteki (Leaflet, fflate) są od wersji 555 wbudowane w stronę – service worker nie pobiera nic z CDN
//   (lista CDN pusta; dawne kopie tych bibliotek service worker usuwa z pamięci telefonu przy aktywacji – OLD_CDN).
// • Kafelki mapy, przejazdy, trasy i pozostałe dane aplikacja zapisuje sama – tych zapytań service worker nie dotyka.
const C='przejazd-app-1';
const SHELL=['./','index.html','manifest.webmanifest','ikony/icon-192.png','ikony/icon-512.png','ikony/icon-maskable-512.png','ikony/apple-touch-icon.png','ikony/favicon-48.png'];
const CDN=[];   // wersja 555: dotąd Leaflet i fflate z cdnjs/jsdelivr – teraz wbudowane w index.html
const OLD_CDN=['https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.js','https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/leaflet.min.css','https://cdn.jsdelivr.net/npm/fflate@0.8.2/umd/index.js'];   // wersja 555: dawne kopie – do usunięcia
const abs=p=>new URL(p,self.registration.scope).href;
const SHELL_SET=()=>new Set(SHELL.map(p=>new URL(p,self.registration.scope).pathname));
self.addEventListener('install',e=>{
  e.waitUntil((async()=>{
    const c=await caches.open(C);
    await Promise.allSettled(SHELL.map(async p=>{const r=await fetch(abs(p),{cache:'no-cache'});if(r.ok)await c.put(abs(p==='./'?'index.html':p),r)}));
    await Promise.allSettled(CDN.map(async u=>{if(await c.match(u))return;const r=await fetch(u,{mode:'no-cors'});if(r.ok||r.type==='opaque')await c.put(u,r)}));
  })());
  self.skipWaiting();
});
self.addEventListener('activate',e=>{
  e.waitUntil((async()=>{for(const k of await caches.keys())if(k!==C&&k.startsWith('przejazd-app-'))await caches.delete(k);
    try{const c=await caches.open(C);await Promise.allSettled(OLD_CDN.map(u=>c.delete(u)))}catch(er){}   // wersja 555: biblioteki są w stronie – dawne kopie z CDN zwalniają miejsce
    await self.clients.claim()})());
});
async function netFirst(req,key,nav){
  const c=await caches.open(C),cached=await c.match(key);
  const net=fetch(nav?req.url:req,nav?{cache:'no-cache',credentials:'same-origin'}:{cache:'no-cache'}).then(r=>{if(r&&r.ok)c.put(key,r.clone()).catch(()=>{});return r});
  if(!cached)return net;
  const slow=new Promise(res=>setTimeout(()=>res(null),4000));
  try{const r=await Promise.race([net,slow]);if(r&&r.ok)return r;return cached}
  catch(err){return cached}
}
self.addEventListener('fetch',e=>{
  const r=e.request;if(r.method!=='GET')return;
  const u=new URL(r.url);
  const root=new URL(self.registration.scope).pathname;
  if(r.mode==='navigate'&&u.origin===location.origin&&(u.pathname===root||u.pathname===root+'index.html')){e.respondWith(netFirst(r,abs('index.html'),true));return}   // tylko strona aplikacji (nie stare wersje v1.html…)
  if(u.origin===location.origin&&SHELL_SET().has(u.pathname)){e.respondWith(netFirst(r,u.pathname.endsWith('/')?abs('index.html'):u.origin+u.pathname,false));return}
  if(CDN.includes(r.url)){e.respondWith(caches.open(C).then(c=>c.match(r.url).then(m=>m||fetch(r).then(x=>{if(x&&(x.ok||x.type==='opaque'))c.put(r.url,x.clone()).catch(()=>{});return x}))));return}
});
