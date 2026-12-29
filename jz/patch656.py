# Wersja 656: „W pobliżu” z włączonym „Ukryj zamknięte”: gdy zostało mniej niż 3 czynne miejsca – „Szukaj dalej” (stacje i ładowarki do 20 km, apteki do 15 km)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("/* ===== END Wersja 655 ===== */\n",
    "/* ===== END Wersja 655 ===== */\n"
    "/* ===== Wersja 656: „W pobliżu” – „Szukaj dalej”, gdy po ukryciu zamkniętych zostało mało miejsc ===== */\n"
    "#srchAlong .ls button.far{display:flex;align-items:center;justify-content:center;gap:6px;width:100%;min-height:40px;margin:8px 0 2px;padding:9px 14px;border-radius:999px;\n"
    "  background:var(--u-surf2);color:var(--u-ink);border:1px solid var(--u-hair);font-weight:600;font-size:.9rem;box-shadow:none}\n"
    "#srchAlong .ls button.far .ic{width:16px;height:16px}\n"
    "#srchAlong .ls button.far:disabled{opacity:.75}\n"
    "/* ===== END Wersja 656 ===== */\n")
# element z Overpass → miejsce listy (wspólne dla nbLoad i nbFar)
rep("    const L=(j.elements||[]).map(e=>{const t=e.tags||{};return {id:e.id,kind:t.amenity==='fuel'?'fuel':t.amenity==='charging_station'?'charge':t.amenity==='pharmacy'?'pharm':'parking',lat:e.lat??(e.center&&e.center.lat),lon:e.lon??(e.center&&e.center.lon),name:(t.name||t.brand)||'',fee:t.fee,cap:t.capacity,oh:t.opening_hours,ev:t.amenity==='charging_station'?evInfo(t):'',osm:osmId(e)}}).filter(x=>x.lat!=null);   // 624: godziny otwarcia\n",
    "    const L=(j.elements||[]).map(nbEl).filter(x=>x.lat!=null);   // 624: godziny otwarcia; 656: nbEl\n")
rep("function nbLoad(p){\n",
r"""function nbEl(e){const t=e.tags||{};return {id:e.id,kind:t.amenity==='fuel'?'fuel':t.amenity==='charging_station'?'charge':t.amenity==='pharmacy'?'pharm':'parking',lat:e.lat??(e.center&&e.center.lat),lon:e.lon??(e.center&&e.center.lon),name:(t.name||t.brand)||'',fee:t.fee,cap:t.capacity,oh:t.opening_hours,ev:t.amenity==='charging_station'?evInfo(t):'',osm:osmId(e)}}
// ---- Wersja 656: „Szukaj dalej” – jedna kategoria w większym promieniu (dopisywana do wyników „W pobliżu”) ----
const NB_FAR={fuel:20000,charge:20000,pharm:15000};
function nbFar(k){
  const R=NB_FAR[k],C=nbC;if(!R||!C)return Promise.reject(new Error('brak'));
  const am={fuel:'fuel',charge:'charging_station',pharm:'pharmacy'}[k];
  const q='[out:json][timeout:25];nwr(around:'+R+','+C.lat.toFixed(5)+','+C.lon.toFixed(5)+')[amenity='+am+'];out center tags;';
  return fetchOverpass(q).then(j=>{
    if(nbC!==C)return;   // w międzyczasie nowe wyniki (np. inne miejsce) – bez dopisywania
    const have=new Set(C.L.map(o=>o.osm||o.kind+o.id));
    for(const e of j.elements||[]){const o=nbEl(e);if(o.lat==null||o.kind!==k)continue;const key=o.osm||o.kind+o.id;if(!have.has(key)){C.L.push(o);have.add(key)}}
    C.far=Object.assign({},C.far,{[k]:R});
  });
}
function nbLoad(p){
""")
# show(c) w „W pobliżu”: komunikat z promieniem i przycisk „Szukaj dalej”
rep("    if(!c.l.length){const w=document.createElement('small');w.className='wait';w.textContent='Brak czynnych teraz – wszystkie w pobliżu są zamknięte (godziny z OpenStreetMap).';ls.append(w)}   // 654\n",
    "    const far=nbC.far&&nbC.far[c.k];   // 656: już szukane dalej\n"
    "    if(!c.l.length){const w=document.createElement('small');w.className='wait';w.textContent='Brak czynnych teraz – wszystkie '+(far?'do '+far/1000+' km':'w pobliżu')+' są zamknięte (godziny z OpenStreetMap).';ls.append(w)}   // 654\n")
rep("      const a=document.createElement('button');a.type='button';a.className='add';a.textContent='Prowadź';a.setAttribute('aria-label','Prowadź do: '+nm);a.onclick=()=>nbGo(o,nm);\n      r.append(tx,a);ls.append(r);\n    }};",
    "      const a=document.createElement('button');a.type='button';a.className='add';a.textContent='Prowadź';a.setAttribute('aria-label','Prowadź do: '+nm);a.onclick=()=>nbGo(o,nm);\n      r.append(tx,a);ls.append(r);\n    }\n"
    "    if(pdHide&&c.l.length<3&&NB_FAR[c.k]&&!far){   // Wersja 656: mało czynnych – szukanie w większym promieniu\n"
    "      const R=NB_FAR[c.k]/1000,x=document.createElement('button');x.type='button';x.className='far';x.innerHTML=icoSvg('search');x.append('Szukaj dalej – do '+R+' km');\n"
    "      x.onclick=()=>{x.disabled=true;x.lastChild.textContent='Szukam do '+R+' km…';const k=c.k;\n"
    "        nbFar(k).then(()=>{if($('srchBox').style.display==='none'||route)return;nbRender();const b=[...$('srchAlong').querySelectorAll('.ch button')].find(y=>y.dataset.k===k);if(b)b.click()})\n"
    "          .catch(()=>{x.disabled=false;x.lastChild.textContent='Nie udało się – spróbuj jeszcze raz'})};\n"
    "      ls.append(x)}\n"
    "  };")
rep('<span id="ver">wersja 655<','<span id="ver">wersja 656<')
open(dst,'w').write(s);print('zapisano',dst)
