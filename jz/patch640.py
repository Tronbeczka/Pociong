# Wersja 640: ostatnie cele w wyszukiwarce – stan teraz pod nazwą, nad miejscowością („otwarte do 20:00”, „zamknięte – otwarcie o 08:00”)
# dla celów z numerem obiektu OSM; godziny ulubionych i ostatnich celów wspólnie jednym zapytaniem
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  {const ids=favs.map(f=>osmOk(f.osm)).filter(Boolean);if(ids.length)try{ohFetchMany(ids)}catch(e){}}   // Wersja 637: godziny otwarcia – jedno zapytanie""",
    """  try{ohWarm()}catch(e){}   // Wersja 637: godziny otwarcia – jedno zapytanie (640: razem z ostatnimi celami)""")
rep("""  const h=document.createElement('b');h.className='h';h.innerHTML=icoSvg('hist')+'Ostatnie cele';b.appendChild(h);
  L.forEach(r=>{const d=document.createElement('div'),sp=document.createElement('span'),x=document.createElement('button'),i=r.label.indexOf(',');
    const ti=(i>0?r.label.slice(0,i):r.label).trim()||r.label,sub=i>0?r.label.slice(i+1).trim():'';
    const tb=document.createElement('b');tb.textContent=ti;sp.append(tb);if(sub){const ts=document.createElement('small');ts.textContent=sub;sp.append(ts)}""",
    """  const h=document.createElement('b');h.className='h';h.innerHTML=icoSvg('hist')+'Ostatnie cele';b.appendChild(h);
  try{ohWarm()}catch(e){}   // Wersja 640: godziny otwarcia
  L.forEach(r=>{const d=document.createElement('div'),sp=document.createElement('span'),x=document.createElement('button'),i=r.label.indexOf(',');
    const ti=(i>0?r.label.slice(0,i):r.label).trim()||r.label,sub=i>0?r.label.slice(i+1).trim():'';
    const tb=document.createElement('b');tb.textContent=ti;sp.append(tb);if(sub){const ts=document.createElement('small');ts.textContent=sub;sp.append(ts)}
    if(osmOk(r.osm))ohFetch({osm:r.osm}).then(z=>{if(!z||!sp.isConnected)return;const ms=nowT()*1000;let st=null;try{st=ohState(ohP(z),ms)}catch(e){}const t=ohTxt(st,ms);if(!t)return;   // 640: stan pod nazwą, nad miejscowością
      const m=document.createElement('small');m.className='oh '+(st.open?'on':'off');m.textContent=t;tb.after(m)}).catch(()=>{});""")
rep("// ---- Wersja 627: podgląd miejsca – godziny otwarcia (OpenStreetMap) nad „Prowadź tutaj” ----\n",r"""function ohWarm(){   // Wersja 640: godziny ulubionych i ostatnich celów – jedno wspólne zapytanie (kolejne wywołania – z pamięci)
  const ids=favs.map(f=>osmOk(f.osm)).concat((places.recent||[]).map(r=>r&&osmOk(r.osm))).filter(Boolean);if(ids.length)ohFetchMany(ids);
}
// ---- Wersja 627: podgląd miejsca – godziny otwarcia (OpenStreetMap) nad „Prowadź tutaj” ----
""")
rep("/* ===== END Wersja 637 ===== */\n","""/* ===== END Wersja 637 ===== */
/* ===== Wersja 640: ostatnie cele – godziny otwarcia ===== */
#srchRec>div>span small.oh{font-weight:600;font-size:.82rem;line-height:1.3;white-space:normal}   /* stan zawija się – godzina nie ginie za wielokropkiem */
#srchRec>div>span small.oh.on{color:#14803c}
#srchRec>div>span small.oh.off{color:#b3261e}
body.night #srchRec>div>span small.oh.on{color:#6fe3a0}
body.night #srchRec>div>span small.oh.off{color:#ff8f80}
/* ===== END Wersja 640 ===== */
""")
rep('<span id="ver">wersja 639<','<span id="ver">wersja 640<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
