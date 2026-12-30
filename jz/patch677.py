# Wersja 677: w czasie jazdy – komunikat „Cel może być zamknięty, gdy dojedziemy” dla apteki albo stacji paliw z dopiskiem „Czynna wtedy apteka: X – 1,5 km
# od celu.” i przyciskiem „Nowy cel” (jak z podglądu miejsca w czasie jazdy: planer z nową trasą); wyszukiwanie wspólne z planerem (ohAltFind)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
old_start="function ohAlt(pt,arr,r){\n  const box=$('ohalt');if(!box)return;box.textContent='';\n"
i=s.index(old_start);j=s.index("// ---- Wersja 662: planer – przystanki z godzinami otwarcia",i)
new=r"""function ohAltFind(pt,arr){   // Wersja 677: najbliższa celu apteka / stacja czynna w chwili arr jeszcze co najmniej 20 min → {nm, la, lo, k, oh, d, w} albo null
  if(!pt||!osmOk(pt.osm)||!isFinite(pt.lat)||!isFinite(pt.lon))return Promise.resolve(null);
  if(!OHX.has(pt.osm))return ohFetch({osm:pt.osm}).then(()=>OHX.has(pt.osm)?ohAltFind(pt,arr):null);   // rodzaj celu nieznany (np. cel z godzinami z listy po ponownym uruchomieniu) – najpierw jego dane z OSM
  const am=OHX.get(pt.osm).am,K=OH_ALT[am];if(!K)return Promise.resolve(null);
  const key=pt.osm+'|'+(+pt.lat).toFixed(4)+','+(+pt.lon).toFixed(4)+'|'+am,C=ohAlt.c||(ohAlt.c=new Map());   // miejsca wokół celu – jedno zapytanie na cel (planer odświeża się co minutę)
  let P=C.get(key);
  if(!P){const q='[out:json][timeout:20];nwr(around:6000,'+(+pt.lat).toFixed(5)+','+(+pt.lon).toFixed(5)+')[amenity='+am+'][opening_hours];out center tags;';
    P=fetchOverpass(q,15000).then(j=>((j&&j.elements)||[]).map(e=>({t:e.tags||{},la:e.lat??(e.center&&e.center.lat),lo:e.lon??(e.center&&e.center.lon),k:osmId(e)})).filter(o=>o.la!=null&&o.lo!=null&&!(o.k&&o.k===pt.osm)));
    P.catch(()=>C.delete(key));if(C.size>20)C.delete(C.keys().next().value);C.set(key,P)}
  return P.then(L=>{
    let best=null,bd=1e9;
    for(const o of L){let st=null;try{st=ohState(ohP(o.t.opening_hours),arr)}catch(er){}
      if(!st||!st.open||(st.at!=null&&st.at-arr<12e5))continue;   // czynna w chwili przyjazdu jeszcze co najmniej 20 min
      const d=dist(pt.lat,pt.lon,o.la,o.lo);if(d<bd){bd=d;best=o}}
    return best?{nm:String(best.t.name||best.t.brand||K[0]).slice(0,60),la:best.la,lo:best.lo,k:best.k,oh:best.t.opening_hours,d:bd,w:K[1]}:null;
  });
}
function ohAlt(pt,arr,r){
  const box=$('ohalt');if(!box)return;box.textContent='';
  ohAltFind(pt,arr).then(a=>{
    if(!a||F.to.pt!==pt||planRoute.r!==r||$('pick').style.display==='none')return;
    const sp=document.createElement('span'),b=document.createElement('b'),g=document.createElement('button');
    sp.append('Czynna wtedy '+a.w+': ',b,' – '+fmtD(a.d)+' od celu');b.textContent=a.nm;
    g.type='button';g.textContent='Prowadź tam';g.setAttribute('aria-label','Prowadź do: '+a.nm);
    g.onclick=()=>{const it={lat:a.la,lon:a.lo,label:a.nm,osm:a.k,oh:a.oh},auto=!route||window.planPend;   // jak wybór celu z podpowiedzi
      F.to.el.value=it.label;F.to.pt=it;$('rinfo').textContent='';try{renderChips()}catch(er){}planRoute();if(auto)window.planPend=true};   // podgląd trasy do „Jedź” (zamknięcie planera go porzuca)
    box.textContent='';box.append(sp,g);
  }).catch(()=>{});
}
"""
s=s[:i]+new+s[j:]
rep("    evToast('⏰ Cel może być zamknięty, gdy dojedziemy',t.charAt(0).toUpperCase()+t.slice(1)+', przyjazd ok. '+hmR(ea)+' (godziny z OpenStreetMap).',null,10000);",
    "    const T2=t.charAt(0).toUpperCase()+t.slice(1)+', przyjazd ok. '+hmR(ea)+' (godziny z OpenStreetMap).',t0=Date.now();\n"
    "    evToast('⏰ Cel może być zamknięty, gdy dojedziemy',T2,null,10000);\n"
    "    ohAltFind(E,ea).then(a=>{   // Wersja 677: czynna wtedy apteka / stacja – dopisek i „Nowy cel”\n"
    "      if(!a||route!==R||endPt!==E||Date.now()-t0>60000)return;\n"
    "      const still=$('evToast').style.display==='block'&&/Cel może być zamknięty/.test($('evT1').textContent),on=id=>{const e=$(id);return !!e&&getComputedStyle(e).display!=='none'};\n"
    "      if(!still&&(on('alarm')||on('wait')||$('dlg').classList.contains('open')||($('evToast').style.display==='block'&&$('evB').children.length)))return;   // komunikat już zniknął, a na ekranie jest coś ważniejszego – bez podpowiedzi\n"
    "      evToast('⏰ Cel może być zamknięty, gdy dojedziemy',T2+' Czynna wtedy '+a.w+': '+a.nm+' – '+fmtD(a.d)+' od celu.',[['Nowy cel',()=>{pickDest({label:a.nm,lat:a.la,lon:a.lo,osm:a.k,oh:a.oh});F.from.el.value='';F.from.pt=null;showPlanner();planRoute()}],['OK',()=>{}]],15000);   // dopisek do komunikatu na ekranie albo – gdy już zniknął (np. wolna odpowiedź serwera) – ten sam komunikat jeszcze raz, z podpowiedzią\n"
    "    }).catch(()=>{});")
rep('<span id="ver">wersja 676<','<span id="ver">wersja 677<')
open(dst,'w').write(s);print('zapisano',dst)
