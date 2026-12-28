# Wersja 627: podgląd miejsca – godziny otwarcia nad „Prowadź tutaj”: „Otwarte do 20:00” (zielone) albo „Zamknięte – otwarcie jutro o 08:00”
# (czerwone). Miejsca z wyszukiwarki (Photon) zachowują numer obiektu OSM (tylko punkty usług: amenity, shop, tourism, leisure, office, craft,
# healthcare) – godziny pobierane jednym małym zapytaniem do Overpass; miejsca z list „W pobliżu” / „Po drodze” mają je od razu.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep(r"""    const city=p.city||p.town||p.village||p.county||'';
    return {lat:f.geometry.coordinates[1],lon:f.geometry.coordinates[0],title,sub:[city,p.postcode,p.state].filter(Boolean).join(', '),label:title+(city?', '+city:'')};""",
    r"""    const city=p.city||p.town||p.village||p.county||'';
    const osm=/^(amenity|shop|tourism|leisure|office|craft|healthcare)$/.test(p.osm_key||'')&&/^[NWR]$/.test(p.osm_type||'')&&/^\d{1,12}$/.test(String(p.osm_id||''))?p.osm_type+p.osm_id:undefined;   // Wersja 627: obiekt OSM (godziny otwarcia)
    return {lat:f.geometry.coordinates[1],lon:f.geometry.coordinates[0],title,sub:[city,p.postcode,p.state].filter(Boolean).join(', '),label:title+(city?', '+city:''),osm};""")
rep("""<button id="brwBack" type="button" data-ic="gps">Wróć do mojej pozycji (GPS)</button>""",
    """<button id="brwBack" type="button" data-ic="gps">Wróć do mojej pozycji (GPS)</button>
<div id="brwOh" role="status" style="display:none"></div>""")
rep("""  const A=$('brwBack'),B=$('brwFav'),C=$('brwGo');if(!A||!B||!C)return;
  B.style.bottom='';C.style.bottom='';   // najpierw położenie z arkusza stylów""","""  const A=$('brwBack'),B=$('brwFav'),C=$('brwGo'),D=$('brwOh');if(!A||!B||!C)return;
  B.style.bottom='';C.style.bottom='';if(D)D.style.bottom='';   // najpierw położenie z arkusza stylów""")
rep("""  put(A,B);put(B,C);
}""","""  put(A,B);put(B,C);if(D)put(C,D);   // 627: godziny otwarcia nad „Prowadź tutaj”
}""")
rep("""  try{sctPlace(it)}catch(e){}   // Wersja 616: miejsce w strefie czystego transportu""","""  try{sctPlace(it)}catch(e){}   // Wersja 616: miejsce w strefie czystego transportu
  try{ohPlace(it)}catch(e){}   // Wersja 627: godziny otwarcia""")
rep("""const q2=$('brwGo');if(q2)q2.style.display='none';""","""const q2=$('brwGo');if(q2)q2.style.display='none';const q3=$('brwOh');if(q3)q3.style.display='none';""")
rep("// ---- Wersja 268: „W pobliżu” – bez trasy: stacje paliw, ładowarki i parkingi wokół auta ----\n",r"""// ---- Wersja 627: podgląd miejsca – godziny otwarcia (OpenStreetMap) nad „Prowadź tutaj” ----
const OHF=new Map();
function ohFetch(it){   // godziny otwarcia miejsca: z listy (it.oh) albo z OSM po numerze obiektu z wyszukiwarki (it.osm, np. „N123”); null – brak
  if(!it)return Promise.resolve(null);if(it.oh)return Promise.resolve(it.oh);
  const m=/^([NWR])(\d{1,12})$/.exec(it.osm||'');if(!m)return Promise.resolve(null);
  if(OHF.has(it.osm))return OHF.get(it.osm);
  const k=it.osm,q='[out:json][timeout:10];'+({N:'node',W:'way',R:'relation'})[m[1]]+'('+m[2]+');out tags;';
  const p=fetchOverpass(q,9000).then(j=>{const e=((j&&j.elements)||[])[0];return (e&&e.tags&&typeof e.tags.opening_hours==='string'&&e.tags.opening_hours)||null}).catch(()=>{OHF.delete(k);return null});
  OHF.set(k,p);if(OHF.size>100)OHF.delete(OHF.keys().next().value);return p;
}
function ohPlace(it){   // pigułka nad przyciskami podglądu: „Otwarte do 20:00” / „Zamknięte – otwarcie jutro o 08:00” / „Otwarte całą dobę”
  const e=$('brwOh');if(!e)return;e.style.display='none';e.textContent='';
  ohFetch(it).then(s=>{
    if(!s||!window.browse||window.browseIt!==it||window.brwLive)return;
    const ms=nowT()*1000;let st=null;try{st=ohState(ohP(s),ms)}catch(x){}
    const t=ohTxt(st,ms);if(!t)return;
    e.className=st.open?'on':'off';e.innerHTML=icoSvg('clock');e.append(t[0].toUpperCase()+t.slice(1));e.title='Godziny otwarcia z OpenStreetMap';
    e.style.display='flex';try{brwStack()}catch(x){}
  }).catch(()=>{});
}
// ---- Wersja 268: „W pobliżu” – bez trasy: stacje paliw, ładowarki i parkingi wokół auta ----
""")
rep("/* ===== END Wersja 624 ===== */\n","""/* ===== END Wersja 624 ===== */
/* ===== Wersja 627: godziny otwarcia w podglądzie miejsca ===== */
#brwOh{position:fixed;left:50%;transform:translateX(-50%);bottom:calc(env(safe-area-inset-bottom,0px) + 264px);z-index:950;align-items:center;gap:6px;width:max-content;max-width:calc(100vw - 148px);box-sizing:border-box;
  padding:7px 14px;border-radius:999px;font-weight:700;font-size:.92rem;line-height:1.25;text-align:left;pointer-events:none;box-shadow:0 0 0 1px var(--u-hair),var(--u-sh2)}
#brwOh .ic{flex:none;width:16px;height:16px}
#brwOh.on{background:#e6f4ea;color:#126b33}
#brwOh.off{background:#fdecea;color:#a8231b}
body.night #brwOh.on{background:#173a27;color:#6fe3a0}
body.night #brwOh.off{background:#3d1a17;color:#ff8f80}
body.ui1 #brwOh{zoom:1.15;max-width:calc((100vw - 148px)/1.15)}
body.ui2 #brwOh{zoom:1.3;max-width:calc((100vw - 148px)/1.3)}
/* ===== END Wersja 627 ===== */
""")
rep('<span id="ver">wersja 626<','<span id="ver">wersja 627<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
