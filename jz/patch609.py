# Wersja 609: strefy czystego transportu (SCT) – obrysy z OSM (przejazdy/sct.json z cotygodniowej akcji GitHub). Planer: wiersz na karcie trasy
# („Strefa czystego transportu: Kraków”) i notatka z linkiem do zasad miasta; przełącznik w ustawieniach (Jazda i bateria).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
# ikona liścia i kolor komunikatu (na potrzeby komunikatów o strefie)
rep(" pill:'M10.83 18.83L18.83 10.83A4 4 0 0 0 13.17 5.17L5.17 13.17A4 4 0 0 0 10.83 18.83zM9.17 9.17l5.66 5.66'\n};",
    " pill:'M10.83 18.83L18.83 10.83A4 4 0 0 0 13.17 5.17L5.17 13.17A4 4 0 0 0 10.83 18.83zM9.17 9.17l5.66 5.66',\n"
    " leaf:'M5.5 18.5C5.5 10.5 10.5 5 19 5c0 8.5-5.5 13.5-13.5 13.5zM5.5 18.5L13.5 10.5'\n};")
rep("['⏰','clock','warn']];","['⏰','clock','warn'],['🌿','leaf','ok']];")
# przełącznik
rep('<label style="font-size:.9rem"><input type="checkbox" id="pkOn" checked> Proponuj parking przy celu</label>',
    '<label style="font-size:.9rem"><input type="checkbox" id="pkOn" checked> Proponuj parking przy celu</label>\n'
    '  <label style="font-size:.9rem"><input type="checkbox" id="sctOn" checked> Strefy czystego transportu na trasie</label>')
rep(" ['mopOn',()=>{}],['pkOn',()=>{}],['crOn',()=>{try{crVis()}catch(e){}}],['xSumOn',()=>{}]].forEach(",
    " ['mopOn',()=>{}],['pkOn',()=>{}],['crOn',()=>{try{crVis()}catch(e){}}],['xSumOn',()=>{}],\n"
    " ['sctOn',()=>{try{renderAlts()}catch(e){}try{if(route)sctRouteSet(route)}catch(e){}}]].forEach(")
rep("  mv('drive',['hudBtn','eco','cvOn','mopOn','pkOn']);","  mv('drive',['hudBtn','eco','cvOn','mopOn','pkOn','sctOn']);")
# miejsce na notatkę pod kartami tras
rep("<div id=\"altlist\"></div><button id=\"pkMap\" class=\"sec\" type=\"button\" data-ic=\"map\" style=\"display:none\">Pokaż trasę na mapie</button><div id=\"fuelInfo\"></div>",
    "<div id=\"altlist\"></div><button id=\"pkMap\" class=\"sec\" type=\"button\" data-ic=\"map\" style=\"display:none\">Pokaż trasę na mapie</button><div id=\"sctinfo\"></div><div id=\"fuelInfo\"></div>")
# dane, geometria, wynik dla trasy
rep("function featOn(id){const e=$(id);return !e||e.checked}\n",
r"""function featOn(id){const e=$(id);return !e||e.checked}
// ================= Wersja 609: strefy czystego transportu (SCT) =================
// Obrysy stref z OpenStreetMap (boundary=low_emission_zone) liczy co tydzień akcja GitHub (tools/sct_pl.py) do przejazdy/sct.json – obok bazy przejazdów
// (te same drogi pobierania: GitHub Pages, potem raw.githubusercontent.com; ostatnia kopia zostaje na urządzeniu). Planer: wiersz na karcie trasy
// i notatka z linkiem do zasad miasta. Wymagań (normy Euro, wyjątki, opłaty) aplikacja nie ocenia – miasta zmieniają je co roku, a w OSM bywają nieaktualne.
var SCT=null,sctNext=0,sctP=null;
const SCT_CITY=[['Warszawa',52.23,21.01],['Kraków',50.06,19.94],['Szczecin',53.43,14.55],['Katowice',50.26,19.02],['Wrocław',51.11,17.03],['Gdańsk',54.35,18.65],['Gdynia',54.52,18.53],
  ['Poznań',52.41,16.93],['Łódź',51.76,19.46],['Lublin',51.25,22.57],['Kielce',50.87,20.63],['Gliwice',50.29,18.67],['Zabrze',50.32,18.79],['Rzeszów',50.04,22.0],['Bydgoszcz',53.12,18.01],
  ['Białystok',53.13,23.16],['Częstochowa',50.81,19.12],['Toruń',53.01,18.6],['Opole',50.67,17.93],['Olsztyn',53.78,20.49]];
function sctDay(){const d=new Date();return d.getFullYear()+'-'+String(d.getMonth()+1).padStart(2,'0')+'-'+String(d.getDate()).padStart(2,'0')}
function sctPrep(j){   // plik z akcji → strefy obowiązujące albo zapowiedziane (zniesione pomijamy); miasto – najbliższe z listy (do 25 km od środka strefy)
  const out=[],today=sctDay(),dt=x=>/^\d{4}-\d\d-\d\d$/.test(x||'')?x:'';
  for(const z of (j&&Array.isArray(j.z))?j.z:[]){
    if(!z||!Array.isArray(z.o)||!Array.isArray(z.bb)||z.bb.length!==4||!z.bb.every(v=>isFinite(v)))continue;
    const o=z.o.filter(r=>Array.isArray(r)&&r.length>=8),tg=z.tags||{},ed=dt(tg.end_date);if(!o.length||(ed&&ed<today))continue;
    const cx=(+z.bb[0]+ +z.bb[2])/2,cy=(+z.bb[1]+ +z.bb[3])/2;let c='',bd=25000;for(const q of SCT_CITY){const d=dist(cy,cx,q[1],q[2]);if(d<bd){bd=d;c=q[0]}}
    const web=String(tg.website||tg.url||'');
    out.push({id:String(z.id||''),nm:String(tg['name:pl']||tg.name||'Strefa Czystego Transportu'),city:c,web:/^https?:\/\/[^\s"'<>]+$/i.test(web)?web:'',sd:dt(tg.start_date),ed,
      bb:z.bb.map(Number),o,i:(Array.isArray(z.i)?z.i:[]).filter(r=>Array.isArray(r)&&r.length>=8)});
  }
  return {t:String((j&&j.t)||''),z:out};
}
async function sctLoad(){   // dane o strefach: z sieci co 12 h; bez sieci – kopia z urządzenia i ponowna próba za godzinę
  if(Date.now()<sctNext)return SCT;
  if(sctP)return sctP;
  sctP=(async()=>{
    const base=window.__xsBase||XS_BASE,raw=window.__xsRaw||XS_RAW;let j=null;
    for(const [u,ms] of [[base+'sct.json',8000],[raw+'sct.json',9000]]){
      const ctl=new AbortController(),to=setTimeout(()=>ctl.abort(),ms);
      try{const r=await fetch(u,{signal:ctl.signal});if(r.ok){const x=await r.json();if(x&&Array.isArray(x.z)){j=x;break}}}catch(e){}finally{clearTimeout(to)}
    }
    if(j){SCT=sctPrep(j);sctNext=Date.now()+12*3600e3;try{await idbQ(idbSet('sct',{t:Date.now(),j}),1500)}catch(e){}}
    else{let m=null;try{m=await idbQ(idbGet('sct'),2500)}catch(e){}if(!SCT&&m&&m.j&&Array.isArray(m.j.z))SCT=sctPrep(m.j);sctNext=Date.now()+3600e3}
    return SCT;
  })();
  try{return await sctP}finally{sctP=null}
}
function sctRingIn(r,lon,lat){let c=false;for(let i=0,j=r.length-2;i<r.length;j=i,i+=2){const yi=r[i+1],yj=r[j+1];if((yi>lat)!==(yj>lat)&&lon<(r[j]-r[i])*(lat-yi)/(yj-yi)+r[i])c=!c}return c}
function sctIn(z,lat,lon){const b=z.bb;return lon>=b[0]&&lon<=b[2]&&lat>=b[1]&&lat<=b[3]&&z.o.some(r=>sctRingIn(r,lon,lat))&&!z.i.some(r=>sctRingIn(r,lon,lat))}
function sctEdge(z,lat,lon){   // m – odległość od najbliższej krawędzi obrysu
  const kx=Math.cos(rad(lat))*111195;let best=1e18;
  for(const r of z.o.concat(z.i))for(let i=2;i<r.length;i+=2){
    const ax=(r[i-2]-lon)*kx,ay=(r[i-1]-lat)*111195,dx=(r[i]-r[i-2])*kx,dy=(r[i+1]-r[i-1])*111195,L=dx*dx+dy*dy;
    let t=L>0?-(ax*dx+ay*dy)/L:0;t=t<0?0:t>1?1:t;const ex=ax+t*dx,ey=ay+t*dy,d=ex*ex+ey*ey;if(d<best)best=d}
  return Math.sqrt(best);
}
const SCT_DEEP=40;   // m – wjazd liczy się dopiero tyle w głąb strefy: ulice graniczne są zwykle poza nią, a obrys biegnie ich osią
function sctLine(P){   // P: [[lat, lon], …] → [{z, al (m od początku trasy do wjazdu; 0 – start w strefie)}] w kolejności trasy, albo null
  if(!SCT||!SCT.z.length||!P||P.length<2)return null;
  let w=1e9,s=1e9,e=-1e9,n=-1e9;for(const p of P){if(p[1]<w)w=p[1];if(p[1]>e)e=p[1];if(p[0]<s)s=p[0];if(p[0]>n)n=p[0]}
  const Z=SCT.z.filter(z=>!(z.bb[0]>e||z.bb[2]<w||z.bb[1]>n||z.bb[3]<s));if(!Z.length)return null;
  const out=[],run=new Map();let al=0;
  const look=(lat,lon,A)=>{for(const z of Z){if(out.some(x=>x.z===z))continue;
    if(!sctIn(z,lat,lon)){run.delete(z);continue}
    if(!run.has(z))run.set(z,A);
    if(sctEdge(z,lat,lon)>=SCT_DEEP)out.push({z,al:run.get(z)})}};
  look(P[0][0],P[0][1],0);
  for(let k=1;k<P.length;k++){   // co ok. 25 m – mała strefa (np. kilkaset metrów w centrum) nie umknie między punktami trasy
    const a=P[k-1],b=P[k],L=dist(a[0],a[1],b[0],b[1]),m=Math.max(1,Math.ceil(L/25));
    for(let q=1;q<=m;q++){const f=q/m;look(a[0]+(b[0]-a[0])*f,a[1]+(b[1]-a[1])*f,al+L*f)}
    al+=L;
  }
  return out.length?out:null;
}
function sctNm(z){return z.city||z.nm}
function sctFut(z){return !!(z.sd&&z.sd>sctDay())}
function sctDate(d){try{return new Date(d+'T12:00:00').toLocaleDateString('pl-PL',{day:'numeric',month:'long',year:'numeric'})}catch(e){return d}}
function sctOf(r){   // strefy na trasie z planera (wynik zapamiętany przy trasie, liczony od nowa po nowych danych)
  if(!r||!r.geometry||!Array.isArray(r.geometry.coordinates)||!featOn('sctOn'))return null;
  if(!SCT){if(!sctOf.w){sctOf.w=1;sctLoad().then(x=>{sctOf.w=0;if(x&&$('pick').style.display!=='none')try{renderAlts()}catch(e){}})}return null}   // jedno pobieranie, potem jedno odświeżenie kart
  if(r._sctV!==SCT){r._sct=sctLine(r.geometry.coordinates.map(c=>[c[1],c[0]]));r._sctV=SCT}
  return r._sct;
}
function sctRow(r){   // wiersz na karcie trasy
  const zs=sctOf(r);if(!zs)return '';
  const t='Strefa czystego transportu: '+zs.map(x=>sctNm(x.z)+(sctFut(x.z)?' (od '+sctDate(x.z.sd)+')':'')).join(', ');
  return '<span class="rcz">'+icoSvg('leaf')+'<span>'+t.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'})[c])+'</span></span>';
}
function sctNote(r){   // notatka pod kartami (wybrana trasa): wymagania i link do zasad miasta
  const el=$('sctinfo');if(!el)return;el.textContent='';const zs=sctOf(r);if(!zs)return;
  el.append(document.createTextNode('Do strefy czystego transportu wjadą tylko auta spełniające jej wymagania (normy emisji spalin) – sprawdź, czy Twoje auto może wjechać.'));
  const W=zs.filter(x=>x.z.web);
  if(W.length){el.append(document.createTextNode(' Zasady: '));W.forEach((x,k)=>{if(k)el.append(document.createTextNode(', '));const a=document.createElement('a');a.href=x.z.web;a.target='_blank';a.rel='noopener';a.textContent=sctNm(x.z);el.append(a)});el.append(document.createTextNode('.'))}
}
function sctRouteSet(R){   // trasa prowadzenia: strefy na niej (dla komunikatu przed wjazdem)
  R.sct=null;if(!featOn('sctOn')||!R.pts)return;
  const go=()=>{if(SCT)R.sct=sctLine(R.pts)};
  if(SCT)go();else sctLoad().then(()=>{try{if(route===R)go()}catch(e){}});
}
setTimeout(()=>{try{if(featOn('sctOn'))sctLoad()}catch(e){}},6000);
""")
rep("  try{demRoute(route)}catch{}   // profil wysokości i strome zjazdy (Wersja 151)\n",
    "  try{demRoute(route)}catch{}   // profil wysokości i strome zjazdy (Wersja 151)\n"
    "  try{sctRouteSet(route)}catch{}   // Wersja 609: strefy czystego transportu na trasie\n")
rep("'<span class=\"rcx'+(xs&&nb?' nb':'')+'\">'+icoSvg('train')+'<span>'+(xs==null?'Sprawdzam przejazdy kolejowe…':xs.length+' '+xPl(xs.length)+(nb?' · bez zapór: '+nb:''))+'</span></span>'+rcStrip(r)+'</span>'+",
    "'<span class=\"rcx'+(xs&&nb?' nb':'')+'\">'+icoSvg('train')+'<span>'+(xs==null?'Sprawdzam przejazdy kolejowe…':xs.length+' '+xPl(xs.length)+(nb?' · bez zapór: '+nb:''))+'</span></span>'+sctRow(r)+rcStrip(r)+'</span>'+")
rep("  // zgłoszenia na wybranej trasie\n  const ev=[];if(sel&&route&&route.pts.length>2){",
    "  try{sctNote(sel)}catch(e){}   // Wersja 609\n  // zgłoszenia na wybranej trasie\n  const ev=[];if(sel&&route&&route.pts.length>2){")
rep("/* ===== END Wersja 607 ===== */",
    "/* ===== END Wersja 607 ===== */\n/* ===== Wersja 609: strefa czystego transportu na karcie trasy i notatka z zasadami ===== */\n"
    "#pick .alt .rcz{display:flex;align-items:center;gap:6px;margin-top:4px;font-size:.88rem;font-weight:600;color:var(--u-ink)}\n"
    "#pick .alt .rcz .ic{flex:none;width:18px;height:18px;vertical-align:0;color:#1f8a4c}\n"
    "body.night #pick .alt .rcz .ic{color:#5fd08f}\n"
    "#pick #sctinfo{margin:10px 2px 0;font-size:.88rem;line-height:1.38;color:var(--u-ink2)}\n"
    "#pick #sctinfo:empty{display:none}\n"
    "#pick #sctinfo a{color:var(--u-acc);font-weight:600}\n"
    "/* ===== END Wersja 609 ===== */")
rep("  try{['altlist','rxinfo','rxList','evinfo','wxinfo','dlst','relev'].forEach(id=>{const e=$(id);if(e)e.innerHTML=''});",
    "  try{['altlist','rxinfo','rxList','evinfo','wxinfo','dlst','relev','sctinfo'].forEach(id=>{const e=$(id);if(e)e.innerHTML=''});")   # bez trasy – bez notatki o strefie
rep('<span id="ver">wersja 608<','<span id="ver">wersja 609<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
