# Wersja 211: pomiar szybkości na telefonie – licznik klatek pokazuje, które warstwy rysowania zabierają najwięcej czasu, i można skopiować podsumowanie ostatnich 30 s
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:90]);s=s.replace(a,b)
rep("""  <label style="font-size:.9rem"><input type="checkbox" id="fpsOn"> Licznik klatek (FPS)</label>""",
    """  <label style="font-size:.9rem"><input type="checkbox" id="fpsOn"> Licznik klatek (FPS) i czas warstw mapy</label>
  <button id="fpsCopy" class="sec">Kopiuj pomiar szybkości</button>""")
rep("""'logon','fpsOn','logdl',""","""'logon','fpsOn','fpsCopy','logdl',""")
rep("""    logOn=false;LSput('logon',false);$('logon').checked=false;$('fpsOn').checked=false;$('fps').style.display='none';""",
    """    logOn=false;LSput('logon',false);$('logon').checked=false;$('fpsOn').checked=false;$('fps').style.display='none';try{pfOn(false)}catch(e){}""")
OLD="""    const el=$('fps');el.style.display='block';el.textContent='FPS '+Math.round(1000/(avg||16))+' · najdłuższa klatka '+Math.round(mx_)+' ms\\nrysowanie '+mk_.toFixed(1)+' ms · mapa '+(pt.length?Math.round(Math.max(...pt))+' ms ×'+pt.length+'/s':'–')+(ecoOn?'\\ntryb oszczędny':'');"""
assert s.count(OLD)==1,s.count(OLD)
s=s.replace(OLD,OLD[:-1]+"+pfSecond(f,fpsS.m,pt);   // Wersja 211: warstwy, które zabierają najwięcej czasu")
rep("""$('fpsOn').onchange=()=>{if(!$('fpsOn').checked)$('fps').style.display='none';fpsPrev=0};""",
r"""$('fpsOn').onchange=()=>{if(!$('fpsOn').checked)$('fps').style.display='none';fpsPrev=0;pfOn(OWNER&&$('fpsOn').checked)};
// ================= Wersja 211: pomiar szybkości – czas warstw rysowania =================
// Przy włączonym liczniku klatek funkcje rysujące są owinięte stoperem: każda warstwa dostaje swój czas własny (bez czasu warstw w niej zagnieżdżonych, np. malowanie
// mapy nie liczy się do przesuwania mapy). Licznik pokazuje co sekundę 4 warstwy, które zabrały najwięcej czasu (w % czasu działania), a „Kopiuj pomiar szybkości”
// kopiuje podsumowanie ostatnich 30 s z danymi urządzenia i ustawieniami – do przesłania. Po wyłączeniu licznika wracają oryginalne funkcje (zero narzutu).
const PF_L=[['drawMarkers','przejazdy, pociągi i reszta'],['xObst','przejazdy, pociągi i reszta'],['drawXMark','przejazdy, pociągi i reszta'],['drawXDot','przejazdy, pociągi i reszta'],
  ['drawXLabels','przejazdy, pociągi i reszta'],['drawVec','przesuwanie mapy'],['paintVec','mapa: tło, drogi, nazwy'],['llDraw','mapa: linie pasów'],['lnBody','mapa: jezdnie z pasami'],
  ['lnStroke','mapa: jezdnie z pasami'],['drawBridges','mapa: mosty'],['drawRailSet','mapa: tory'],['demDraw','mapa: rzeźba terenu'],['drawBuildings3D','budynki 3D'],
  ['drawRadar','radar opadów'],['drawHeat','przejechane ulice'],['updCarSnap','auto'],['carShadow','auto'],['drawZebras','przejścia dla pieszych'],['drawTrail','ślad za autem'],
  ['drawAlts','trasa'],['drawRouteTop','trasa'],['altLabels','trasa'],['drawTurnArrow','strzałki manewrów'],['drawLaneArrow','strzałki manewrów'],['drawJunction','strzałki manewrów'],
  ['drawSignsAll','ikonki (znaki, fotoradary…)'],['drawFriends','znajomi'],['drawWx','pogoda na mapie'],['drawSeasonFx','efekty sezonowe'],['drawPlaces','nazwy miejscowości'],['skyUpd','niebo']];
const PF={on:false,orig:new Map(),st:[],sec:new Map(),hist:[],ts:0};
function pfOn(on){
  on=!!on;if(on===PF.on)return;PF.on=on;
  if(on){
    for(const [n,l] of PF_L){const f=window[n];if(typeof f!=='function'||PF.orig.has(n))continue;
      const w=function(){const t0=performance.now();PF.st.push(0);try{return f.apply(this,arguments)}finally{const dt=performance.now()-t0,ch=PF.st.pop();PF.sec.set(l,(PF.sec.get(l)||0)+dt-ch);if(PF.st.length)PF.st[PF.st.length-1]+=dt}};
      for(const k of Object.keys(f))w[k]=f[k];   // stan trzymany na funkcji (np. drawVec.sp) przechodzi na stoper…
      PF.orig.set(n,{f,w});window[n]=w}
    PF.sec=new Map();PF.hist=[];PF.ts=performance.now();PF.st=[];
  }else{
    for(const [n,{f,w}] of PF.orig){for(const k of Object.keys(w))f[k]=w[k];if(window[n]===w)window[n]=f}   // …i wraca na oryginał
    PF.orig.clear();PF.st=[];
  }
}
function pfPct(p){return (p>=9.95?String(Math.round(p)):p.toFixed(1).replace('.',','))+'%'}
function pfSecond(f,m,pt){   // co sekundę (z licznika klatek): zapis do historii i 4 najcięższe warstwy do licznika
  const now=performance.now(),dt=Math.max(1,now-(PF.ts||now-1000));PF.ts=now;
  const sec=PF.sec;PF.sec=new Map();
  PF.hist.push({dt,fr:f.length,fs:f.slice(),mk:m.reduce((a,b)=>a+b,0),mkn:m.length,pt:pt.slice(),sec});if(PF.hist.length>30)PF.hist.shift();
  if(!PF.on||!sec.size)return '';
  return '\nnajwięcej czasu:'+[...sec].sort((a,b)=>b[1]-a[1]).slice(0,4).map(([l,ms])=>'\n '+l+' '+pfPct(ms/dt*100)).join('');
}
function pfReport(){
  const H=PF.hist.filter(h=>h.sec.size);if(!H.length)return null;
  const T=H.reduce((a,h)=>a+h.dt,0),F=H.reduce((a,h)=>a+h.fr,0),fs=[].concat(...H.map(h=>h.fs)).sort((a,b)=>a-b),pts=[].concat(...H.map(h=>h.pt));
  const mk=H.reduce((a,h)=>a+h.mk,0),mkn=H.reduce((a,h)=>a+h.mkn,0),S=new Map(),q=p=>fs.length?fs[Math.min(fs.length-1,Math.floor(fs.length*p))]:0,n1=x=>String(Math.round(x*10)/10).replace('.',',');
  for(const h of H)for(const [l,ms] of h.sec)S.set(l,(S.get(l)||0)+ms);
  const st=[];
  try{st.push('widok '+(tiltDeg>8?'3D ('+Math.round(tiltDeg)+'°)':'płaski'))}catch(e){}
  try{st.push(night?'noc':'dzień')}catch(e){}
  try{if(ecoOn)st.push('tryb oszczędny')}catch(e){}
  try{st.push('linie pasów '+(llOn?'tak':'nie'))}catch(e){}
  try{st.push('znaki: '+sigDens)}catch(e){}
  try{st.push('przybliżenie '+n1(scaleCur)+' px/m')}catch(e){}
  try{if(route)st.push('trasa '+n1(route.len/1000)+' km')}catch(e){}
  const L=['Pomiar szybkości – '+(($('ver')||{}).textContent||'')+', '+new Date().toLocaleString('pl-PL'),
    'Urządzenie: '+navigator.userAgent,
    'Ekran: '+innerWidth+'×'+innerHeight+' px, gęstość '+(window.devicePixelRatio||1)+(navigator.hardwareConcurrency?', rdzenie: '+navigator.hardwareConcurrency:'')+(navigator.deviceMemory?', pamięć: '+navigator.deviceMemory+' GB':''),
    'Ustawienia: '+st.join(', '),
    'Ostatnie '+Math.round(T/1000)+' s: '+Math.round(F/(T/1000))+' klatek na sekundę; połowa klatek krótsza niż '+Math.round(q(.5))+' ms, 95% krótszych niż '+Math.round(q(.95))+' ms, najdłuższa '+Math.round(fs.length?fs[fs.length-1]:0)+' ms',
    'Rysowanie nakładki: średnio '+n1(mkn?mk/mkn:0)+' ms na klatkę; malowanie mapy: '+pts.length+' razy'+(pts.length?' (średnio '+Math.round(pts.reduce((a,b)=>a+b,0)/pts.length)+' ms, najdłużej '+Math.round(Math.max(...pts))+' ms)':''),
    'Czas warstw (% czasu działania):'];
  for(const [l,ms] of [...S].sort((a,b)=>b[1]-a[1]))if(ms/T*100>=.05)L.push('  '+l+': '+pfPct(ms/T*100));
  return L.join('\n');
}
$('fpsCopy').onclick=async()=>{
  const txt=pfReport();
  if(!txt){note('Brak pomiaru','Włącz „Licznik klatek”, pojeźdź albo poprzesuwaj mapę przez kilkanaście sekund i spróbuj ponownie.');return}
  try{await navigator.clipboard.writeText(txt);note('Skopiowano pomiar szybkości','Wklej go w wiadomości.');return}catch(e){}
  dlg({ic:'copy',title:'Pomiar szybkości',text:txt,left:true,ok:'Zamknij',no:false});
};""")
rep('<span id="ver">wersja 210<','<span id="ver">wersja 211<')
open(dst,'w').write(s);print('zapisano',dst)
