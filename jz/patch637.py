# Wersja 637: ulubione miejsca w wyszukiwarce – pod nazwą stan teraz („otwarte do 20:00”, „zamknięte – otwarcie jutro o 08:00”,
# „otwarte całą dobę”) dla miejsc z numerem obiektu OSM; godziny wszystkich ulubionych jednym zapytaniem (pamiętane w czasie sesji)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  const h=document.createElement('b');h.className='h';h.innerHTML=icoSvg('star')+'Ulubione miejsca';b.appendChild(h);
  favs.forEach((f,i)=>{const d=document.createElement('div'),sp=document.createElement('span'),x=document.createElement('button');
    sp.textContent=f.title;x.type='button';x.textContent='✕';x.setAttribute('aria-label','Usuń z ulubionych: '+f.title);""",
    """  const h=document.createElement('b');h.className='h';h.innerHTML=icoSvg('star')+'Ulubione miejsca';b.appendChild(h);
  {const ids=favs.map(f=>osmOk(f.osm)).filter(Boolean);if(ids.length)try{ohFetchMany(ids)}catch(e){}}   // Wersja 637: godziny otwarcia – jedno zapytanie
  favs.forEach((f,i)=>{const d=document.createElement('div'),sp=document.createElement('span'),x=document.createElement('button');
    sp.textContent=f.title;x.type='button';x.textContent='✕';x.setAttribute('aria-label','Usuń z ulubionych: '+f.title);
    if(osmOk(f.osm))ohFetch(f).then(z=>{if(!z||!sp.isConnected)return;const ms=nowT()*1000;let st=null;try{st=ohState(ohP(z),ms)}catch(e){}const t=ohTxt(st,ms);if(!t)return;
      const ft=document.createElement('span'),m=document.createElement('small');ft.className='ft';ft.textContent=f.title;m.className='oh '+(st.open?'on':'off');m.textContent=t;sp.textContent='';sp.append(ft,m)}).catch(()=>{});   // 637""")
rep("// ---- Wersja 627: podgląd miejsca – godziny otwarcia (OpenStreetMap) nad „Prowadź tutaj” ----\n",r"""// ---- Wersja 637: godziny otwarcia wielu miejsc jednym zapytaniem (ulubione) ----
function ohFetchMany(L){   // L – numery obiektów („N1”, „W2”); te, których nie ma w pamięci – jednym zapytaniem; wynik w OHF (jak ohFetch)
  const need=[...new Set(L.filter(k=>osmOk(k)&&!OHF.has(k)))].slice(0,40);
  if(need.length){
    const g={N:[],W:[],R:[]};need.forEach(k=>g[k[0]].push(k.slice(1)));
    const q='[out:json][timeout:15];('+(g.N.length?'node(id:'+g.N.join(',')+');':'')+(g.W.length?'way(id:'+g.W.join(',')+');':'')+(g.R.length?'relation(id:'+g.R.join(',')+');':'')+');out tags;';
    const P=fetchOverpass(q,12000).then(j=>{const m=new Map();for(const e of (j&&j.elements)||[]){const k=osmId(e);if(k)m.set(k,(e.tags&&typeof e.tags.opening_hours==='string'&&e.tags.opening_hours)||null)}return m});
    need.forEach(k=>OHF.set(k,P.then(m=>m.get(k)||null,()=>{OHF.delete(k);return null})));
  }
  return Promise.all(L.map(k=>OHF.get(k)||Promise.resolve(null)));
}
// ---- Wersja 627: podgląd miejsca – godziny otwarcia (OpenStreetMap) nad „Prowadź tutaj” ----
""")
rep("/* ===== END Wersja 628 ===== */\n","""/* ===== END Wersja 628 ===== */
/* ===== Wersja 637: ulubione – godziny otwarcia pod nazwą ===== */
#srchFavs>div>span .ft{display:block;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#srchFavs>div>span small.oh{display:block;margin-top:1px;font-size:.82rem;font-weight:600;line-height:1.3;white-space:normal}   /* stan zawija się do drugiego wiersza – godzina otwarcia nie ginie za wielokropkiem */
#srchFavs>div>span small.oh.on{color:#14803c}
#srchFavs>div>span small.oh.off{color:#b3261e}
body.night #srchFavs>div>span small.oh.on{color:#6fe3a0}
body.night #srchFavs>div>span small.oh.off{color:#ff8f80}
/* ===== END Wersja 637 ===== */
""")
rep('<span id="ver">wersja 636<','<span id="ver">wersja 637<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
