# Wersja 675: planer – cel (apteka albo stacja paliw) zamknięty w chwili przyjazdu: „Czynna wtedy: Apteka X – 1,4 km od celu” z przyciskiem „Prowadź tam”
# (najbliższa celu, czynna co najmniej 20 min po przyjeździe, według godzin z OpenStreetMap)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep('<div id="ohinfo"></div><div id="ohvia"></div>','<div id="ohinfo"></div><div id="ohalt"></div><div id="ohvia"></div>')
rep("/* ===== END Wersja 673 ===== */\n",
    "/* ===== END Wersja 673 ===== */\n"
    "/* ===== Wersja 675: planer – czynna wtedy apteka / stacja zamiast zamkniętego celu ===== */\n"
    "#pick #ohalt:empty{display:none}\n"
    "#pick #ohalt{display:flex;align-items:center;gap:10px;margin:8px 2px 0;padding:8px 8px 8px 12px;border-radius:14px;background:var(--u-surf2);color:var(--u-ink);font-size:.88rem;line-height:1.35}\n"
    "#pick #ohalt span{flex:1;min-width:0}\n"
    "#pick #ohalt span b{font-weight:700}\n"
    "#pick #ohalt button{flex:none;min-height:38px;padding:8px 13px;border-radius:999px;font-size:.86rem;font-weight:700;background:var(--u-acc);color:#fff;box-shadow:none}\n"
    "body.night #pick #ohalt button{color:#0b1220}\n"
    "/* ===== END Wersja 675 ===== */\n")
# OHX – także rodzaj miejsca (amenity), nie tylko telefon
rep("function ohxPut(k,t){const ph=telOf(t);if(!k)return;if(OHX.size>600)OHX.delete(OHX.keys().next().value);if(ph)OHX.set(k,{ph});else OHX.delete(k)}",
    "function ohxPut(k,t){if(!k||!t)return;const ph=telOf(t),am=typeof t.amenity==='string'?t.amenity:'';if(OHX.size>600&&!OHX.has(k))OHX.delete(OHX.keys().next().value);OHX.set(k,{ph,am})}   // 675: także rodzaj (amenity)")
rep("  const el=$('ohinfo');if(!el)return;el.textContent='';el.className='';\n  ['role','tabindex','aria-haspopup','title'].forEach(a=>el.removeAttribute(a));el.onclick=el.onkeydown=null;   // 653\n",
    "  const el=$('ohinfo');if(!el)return;el.textContent='';el.className='';\n  ['role','tabindex','aria-haspopup','title'].forEach(a=>el.removeAttribute(a));el.onclick=el.onkeydown=null;   // 653\n"
    "  {const al=$('ohalt');if(al)al.textContent=''}   // 675\n")
rep("    el.className=hu?'unk':st.open?'on':'off';el.innerHTML=icoSvg('clock');",
    "    if(!hu&&!st.open)try{ohAlt(pt,arr,r)}catch(e){}   // Wersja 675: czynna wtedy w pobliżu celu\n"
    "    el.className=hu?'unk':st.open?'on':'off';el.innerHTML=icoSvg('clock');")
rep("// ---- Wersja 662: planer – przystanki z godzinami otwarcia",
r"""// ---- Wersja 675: cel zamknięty w chwili przyjazdu – najbliższa celu apteka / stacja paliw czynna wtedy (co najmniej 20 min) ----
const OH_ALT={pharmacy:['Apteka','apteka'],fuel:['Stacja paliw','stacja']};
function ohAlt(pt,arr,r){
  const box=$('ohalt');if(!box)return;box.textContent='';
  const x=osmOk(pt.osm)?OHX.get(pt.osm):null,am=x&&x.am,K=OH_ALT[am];if(!K||!isFinite(pt.lat)||!isFinite(pt.lon))return;
  const key=pt.osm+'|'+(+pt.lat).toFixed(4)+','+(+pt.lon).toFixed(4)+'|'+am,C=ohAlt.c||(ohAlt.c=new Map());   // miejsca wokół celu – jedno zapytanie na cel (planer odświeża się co minutę)
  let P=C.get(key);
  if(!P){const q='[out:json][timeout:20];nwr(around:6000,'+(+pt.lat).toFixed(5)+','+(+pt.lon).toFixed(5)+')[amenity='+am+'][opening_hours];out center tags;';
    P=fetchOverpass(q,15000).then(j=>((j&&j.elements)||[]).map(e=>({t:e.tags||{},la:e.lat??(e.center&&e.center.lat),lo:e.lon??(e.center&&e.center.lon),k:osmId(e)})).filter(o=>o.la!=null&&o.lo!=null&&!(o.k&&o.k===pt.osm)));
    P.catch(()=>C.delete(key));if(C.size>20)C.delete(C.keys().next().value);C.set(key,P)}
  P.then(L=>{
    if(F.to.pt!==pt||planRoute.r!==r||$('pick').style.display==='none')return;
    let best=null,bd=1e9;
    for(const o of L){let st=null;try{st=ohState(ohP(o.t.opening_hours),arr)}catch(er){}
      if(!st||!st.open||(st.at!=null&&st.at-arr<12e5))continue;   // czynna w chwili przyjazdu jeszcze co najmniej 20 min
      const d=dist(pt.lat,pt.lon,o.la,o.lo);if(d<bd){bd=d;best=o}}
    if(!best)return;
    const nm=String(best.t.name||best.t.brand||K[0]).slice(0,60),sp=document.createElement('span'),b=document.createElement('b'),g=document.createElement('button');
    sp.append('Czynna wtedy '+K[1]+': ',b,' – '+fmtD(bd)+' od celu');b.textContent=nm;
    g.type='button';g.textContent='Prowadź tam';g.setAttribute('aria-label','Prowadź do: '+nm);
    g.onclick=()=>{const it={lat:best.la,lon:best.lo,label:nm,osm:best.k,oh:best.t.opening_hours},auto=!route||window.planPend;   // jak wybór celu z podpowiedzi
      F.to.el.value=it.label;F.to.pt=it;$('rinfo').textContent='';try{renderChips()}catch(er){}planRoute();if(auto)window.planPend=true};   // podgląd trasy do „Jedź” (zamknięcie planera go porzuca)
    box.textContent='';box.append(sp,g);
  }).catch(()=>{});
}
// ---- Wersja 662: planer – przystanki z godzinami otwarcia""")
rep('<span id="ver">wersja 674<','<span id="ver">wersja 675<')
open(dst,'w').write(s);print('zapisano',dst)
