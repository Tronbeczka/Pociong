# Wersja 215: pełna mapa trasy w telefonie – oba przyciski pobierają to samo (mapa z bliska i widok oddalony, przejazdy, znaki i światła, pasy, fotoradary,
# wysokość terenu), a nowe ustawienie pozwala pobierać trasę samoczynnie po jej wyznaczeniu (domyślnie przez Wi-Fi)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:90]);s=s.replace(a,b)
def cut2(a,end,new):   # zastąp tekst od a do końca pierwszego „end” po nim (włącznie)
    global s
    assert s.count(a)==1,('a',s.count(a),a[:80]);i0=s.index(a);i1=s.index(end,i0)+len(end);assert 0<i1-i0<3000,(i1-i0)
    s=s[:i0]+new+s[i1:]
def cut(a,b,new):
    global s
    assert s.count(a)==1,('a',s.count(a),a[:80]);i0=s.index(a);i1=s.index(b,i0);assert 0<i1-i0<4000,(i1-i0)
    s=s[:i0]+new+s[i1:]
rep('''  <button id="dlroute" class="sec">Pobierz trasę offline (mapa, znaki, pasy, wysokość)</button>''',
    '''  <button id="dlroute" class="sec">Pobierz trasę offline (mapa, przejazdy, znaki, pasy, fotoradary, wysokość)</button>
  <select id="offAuto" class="sec"><option value="wifi">Mapa trasy offline: sama, przez Wi-Fi</option><option value="always">Mapa trasy offline: sama, zawsze</option><option value="off">Mapa trasy offline: tylko przyciskiem</option></select>''')
rep("""'dlarea','dlroute','dlast',""","""'dlarea','dlroute','dlast','offAuto',""")
# przycisk w planerze: całość
cut2("$('dlmap').onclick=async()=>{","  $('dlmap').disabled=false;\n};\n",r"""$('dlmap').onclick=async()=>{   // Wersja 215: to samo co „Pobierz trasę offline” w Ustawieniach – całość
  if(!route||$('dlmap').disabled)return;$('dlmap').disabled=true;const st=t=>{$('dlst').textContent=t};
  try{await routeOffline(route,st)}catch(e){st('Nie udało się pobrać: '+e.message)}
  $('dlmap').disabled=false;
};
""")
cut("$('dlroute').onclick=async()=>{","$('sigDens').value=sigDens;",r"""$('dlroute').onclick=async()=>{   // Wersja 215: całość (wspólna z przyciskiem w planerze)
  const b=$('dlroute'),st=t=>{$('dlast').textContent=t};
  if(b.disabled)return;
  if(!route||!(route.len>0)){st('Najpierw wyznacz trasę, potem pobierz ją offline.');return}
  b.disabled=true;
  try{const r=await routeOffline(route,st);if(r)bbEv('offline','pobrano trasę: '+r.tiles+' kafelków')}catch(e){st('Błąd: '+e.message)}
  b.disabled=false;
};
// ================= Wersja 215: pełna mapa trasy w telefonie, także sama =================
// Dotąd były dwa przyciski i każdy pobierał co innego: w planerze mapę i przejazdy, w Ustawieniach mapę, znaki, pasy i wysokość terenu (bez przejazdów); żaden
// nie pobierał widoku oddalonego mapy ani fotoradarów. Teraz oba pobierają całość: mapę z bliska (z14) i widok oddalony (z12, z10, z8), przejazdy kolejowe, znaki
// i światła, pasy, fotoradary i wysokość terenu – wszystko zostaje w pamięci telefonu (mapa 30 dni). Nowe ustawienie „Mapa trasy offline”: sama przez Wi-Fi
// (domyślnie), sama zawsze albo tylko przyciskiem – po wyznaczeniu trasy aplikacja pobiera ją w tle, więc bez zasięgu mapa i ostrzeżenia nie znikają.
let offBusy=null;
async function routeOffline(R,st){
  st=st||(()=>{});
  if(offBusy&&offBusy.R===R){offBusy.L.push(st);try{st(offBusy.last||'Pobieranie trasy trwa…')}catch(e){}return offBusy.p}   // to samo pobieranie już trwa (np. samoczynne) – czekamy na nie i pokazujemy jego postęp
  const o={R,L:[st],last:''},say=t=>{o.last=t;for(const f of o.L)try{f(t)}catch(e){}};
  o.p=routeOffline0(R,say);offBusy=o;
  try{return await o.p}finally{if(offBusy===o)offBusy=null}
}
async function routeOffline0(R,st){
  const tpl=await ofmUrl(),res={tiles:0,all:0,km:null,x:0,sg:0,ln:0,cam:0,dem:0};
  const tid=(z,q)=>{const n=Math.pow(2,z);return [Math.floor((q[1]+180)/360*n),Math.floor((1-Math.log(Math.tan(rad(q[0]))+1/Math.cos(rad(q[0])))/Math.PI)/2*n)]};
  for(const [z,step,rr,cap,nm] of [[14,500,1,700,'Mapa trasy'],[12,2000,1,160,'Mapa trasy – widok oddalony'],[10,6000,1,60,'Mapa trasy – widok całej trasy'],[8,20000,1,24,'Mapa trasy – widok całej trasy']]){
    const set=new Map();
    for(let d=0;d<=R.len+step;d+=step){
      const [tx,ty]=tid(z,routeAt(R,Math.min(d,R.len)));let full=false;
      for(let dy=-rr;dy<=rr;dy++)for(let dx=-rr;dx<=rr;dx++){if(set.size>=cap){full=true;break}set.set((tx+dx)+'/'+(ty+dy),[tx+dx,ty+dy])}
      if(full){if(z===14)res.km=Math.max(1,Math.round(d/1000));break}
    }
    const L=[...set.values()];res.all+=L.length;let ok=0;
    for(let k=0;k<L.length;k+=6){await Promise.allSettled(L.slice(k,k+6).map(([x,y])=>tileBuf(tpl,z,x,y).then(()=>ok++)));st(nm+': '+ok+' / '+L.length+' kafelków')}
    res.tiles+=ok;
  }
  st('Przejazdy kolejowe wzdłuż trasy…');
  const stR=await xStaticRoute(R.pts).catch(()=>null);   // komórki własnej bazy przejazdów zapisują się w pamięci urządzenia
  if(stR&&stR.full)res.x=stR.elements.length;
  else for(let d=0,c=0;d<=R.len&&c<40;d+=6000,c++){
    const q=routeAt(R,d);try{await cachedOverpass('x|'+Math.round(q[0]*20)+'|'+Math.round(q[1]*13),'[out:json][timeout:20];node(around:4000,'+q[0]+','+q[1]+')["railway"="level_crossing"];out;');res.x=-1}catch(e){}
    st('Przejazdy kolejowe: '+(c+1)+' / '+Math.min(40,Math.ceil(R.len/6000)+1));
  }
  const cells=new Map(),cc=new Map();
  for(let d=0;d<=R.len+300;d+=500){const q=routeAt(R,Math.min(d,R.len));
    const iy=Math.floor(q[0]/SG_CELL.y),ix=Math.floor(q[1]/SG_CELL.x);cells.set(iy+'|'+ix,{iy,ix,k:iy+'|'+ix});
    const cx=Math.floor(q[1]/CAM_DLON),cy=Math.floor(q[0]/CAM_DLAT);cc.set(cx+'|'+cy,[cx,cy,cx+'|'+cy])}
  const cl=[...cells.values()].slice(0,45);
  for(let k=0;k<cl.length;k++){
    const c=cl[k];st('Znaki, światła i pasy: '+(k+1)+' / '+cl.length);
    if(!sgCells.has(c.k)){try{while(signsBusy)await new Promise(r=>setTimeout(r,200));signsBusy=true;try{await sgFetchCell(c);res.sg++}finally{signsBusy=false}}catch{}}else res.sg++;
    try{await lnLoadCell(c.ix,c.iy);res.ln++}catch{}
  }
  try{sgMerge(last?last.lat:0,last?last.lon:0)}catch{}
  const ccl=[...cc.values()].slice(0,40);
  for(let k=0;k<ccl.length;k++){const [cx,cy,key]=ccl[k];st('Fotoradary: '+(k+1)+' / '+ccl.length);
    const c=camCells.get(key);if(c&&c.ok){res.cam++;continue}
    try{await camCell(cx,cy,key);if(camCells.get(key)&&camCells.get(key).ok)res.cam++}catch{}}
  try{st('Wysokość terenu wzdłuż trasy…');res.dem=await demPrefetchRoute(R)||0}catch{}
  const parts=[res.tiles+' kafelków mapy',res.x>0?res.x+' przejazdów kolejowych':res.x<0?'przejazdy kolejowe':'',res.sg?'znaki i światła':'',res.ln?'pasy':'',res.cam?'fotoradary':'',res.dem?'wysokość terenu':''].filter(Boolean);
  st(res.tiles?'Gotowe – trasa jest w telefonie: '+parts.join(', ')+'.'+(res.km?' Trasa jest bardzo długa – mapa z bliska do ok. '+res.km+' km.':''):'Nie udało się pobrać mapy trasy (brak internetu?).');
  R.offAt=Date.now();
  return res;
}
var offAuto=LSget('offAuto','wifi');
$('offAuto').value=offAuto;$('offAuto').onchange=()=>{offAuto=$('offAuto').value;LSput('offAuto',offAuto)};
function offWifi(){try{const c=navigator.connection;return !!c&&!c.saveData&&(c.type==='wifi'||c.type==='ethernet')}catch(e){return false}}
function offAutoStart(R){   // po wyznaczeniu trasy: pobieranie w tle (zgodnie z ustawieniem; bez oszczędzania danych; tylko z internetem)
  if(!R||offAuto==='off'||navigator.onLine===false)return;
  try{if(navigator.connection&&navigator.connection.saveData)return}catch(e){}
  if(offAuto==='wifi'&&!offWifi())return;
  setTimeout(()=>{if(route!==R||R.offAt)return;routeOffline(R,t=>{try{if(route===R)$('dlst').textContent=t}catch(e){}}).catch(()=>{})},4000);   // chwilę po starcie: najpierw trasa, przejazdy i pogoda
}
""")
rep("""    loadWeather(route);loadPoi(route);renderChips();$('dlmap').style.display='block';
    startTrip(a,b,r);loadRouteCrossings(route,planRoute.dt);loadZones(route);fuelPlan();""","""    loadWeather(route);loadPoi(route);renderChips();$('dlmap').style.display='block';
    startTrip(a,b,r);loadRouteCrossings(route,planRoute.dt);loadZones(route);fuelPlan();offAutoStart(route);   // Wersja 215: mapa trasy w telefonie sama""")
rep("""  loadWeather(route);loadPoi(route);startTrip(ab.a,ab.b,r);loadRouteCrossings(route,planRoute.dt);loadZones(route);fuelPlan();""","""  loadWeather(route);loadPoi(route);startTrip(ab.a,ab.b,r);loadRouteCrossings(route,planRoute.dt);loadZones(route);fuelPlan();offAutoStart(route);""")
rep('<span id="ver">wersja 214<','<span id="ver">wersja 215<')
open(dst,'w').write(s);print('zapisano',dst)
