# Wersja 628: planer – godziny otwarcia celu w chwili przyjazdu (z OpenStreetMap): pod trasami „Cel: otwarte do 20:00” albo
# „Cel: zamknięte, gdy dojedziemy – otwarcie jutro o 08:00”; uwzględnia wybraną trasę i godzinę wyjazdu. Cel z wyszukiwarki,
# z podglądu miejsca („Prowadź tutaj”) i z list „W pobliżu” / „Po drodze” niesie numer obiektu OSM albo godziny.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""d.onclick=()=>{clearTimeout(sugTimer);sugTok++;F[k].el.value=it.label;F[k].pt={lat:it.lat,lon:it.lon,label:it.label};""",
    """d.onclick=()=>{clearTimeout(sugTimer);sugTok++;F[k].el.value=it.label;F[k].pt={lat:it.lat,lon:it.lon,label:it.label,osm:it.osm,oh:it.oh};""")   # 628
rep("""function pickDest(pt){F.to.el.value=pt.label;F.to.pt={lat:pt.lat,lon:pt.lon,label:pt.label};""",
    """function pickDest(pt){F.to.el.value=pt.label;F.to.pt={lat:pt.lat,lon:pt.lon,label:pt.label,osm:pt.osm,oh:pt.oh};""")   # 628: godziny otwarcia celu
rep("""['Nowy cel',()=>{pickDest({label:lab,lat:it.lat,lon:it.lon});""","""['Nowy cel',()=>{pickDest({label:lab,lat:it.lat,lon:it.lon,osm:it.osm,oh:it.oh});""")
rep("""  F.to.el.value=it.label||it.title;F.to.pt={lat:it.lat,lon:it.lon,label:it.label||it.title};
  F.from.el.value='';F.from.pt=null;""","""  F.to.el.value=it.label||it.title;F.to.pt={lat:it.lat,lon:it.lon,label:it.label||it.title,osm:it.osm,oh:it.oh};   // 628: godziny otwarcia celu
  F.from.el.value='';F.from.pt=null;""")
rep("""<div id="sctinfo"></div>""","""<div id="sctinfo"></div><div id="ohinfo"></div>""")
rep("""['altlist','rxinfo','rxList','evinfo','wxinfo','dlst','relev','sctinfo'].forEach(""","""['altlist','rxinfo','rxList','evinfo','wxinfo','dlst','relev','sctinfo','ohinfo'].forEach(""")
rep("""  try{sctNote(sel)}catch(e){}   // Wersja 609""","""  try{sctNote(sel)}catch(e){}   // Wersja 609
  try{ohDest(sel)}catch(e){}   // Wersja 628: godziny otwarcia celu w chwili przyjazdu""")
rep("// ---- Wersja 268: „W pobliżu” – bez trasy: stacje paliw, ładowarki i parkingi wokół auta ----\n",r"""// ---- Wersja 628: planer – godziny otwarcia celu w chwili przyjazdu ----
function ohDest(r){
  const el=$('ohinfo');if(!el)return;el.textContent='';el.className='';
  const pt=F.to&&F.to.pt;if(!pt||!r||!isFinite(r.duration)||(!pt.oh&&!pt.osm))return;
  ohFetch(pt).then(s=>{
    if(!s||F.to.pt!==pt||planRoute.r!==r||$('pick').style.display==='none')return;
    const arr=(planRoute.dt instanceof Date?planRoute.dt.getTime():nowT()*1000)+r.duration*1000;
    let st=null;try{st=ohState(ohP(s),arr)}catch(e){}
    const t=ohTxt(st,arr,1);if(!t)return;
    el.className=st.open?'on':'off';el.innerHTML=icoSvg('clock');
    const x=document.createElement('span');x.textContent='Cel: '+t+' (godziny z OpenStreetMap)';el.append(x);
  }).catch(()=>{});
}
// ---- Wersja 268: „W pobliżu” – bez trasy: stacje paliw, ładowarki i parkingi wokół auta ----
""")
rep("/* ===== END Wersja 627 ===== */\n","""/* ===== END Wersja 627 ===== */
/* ===== Wersja 628: planer – godziny otwarcia celu ===== */
#pick #ohinfo{display:flex;align-items:flex-start;gap:7px;margin:10px 2px 0;font-size:.88rem;line-height:1.38;font-weight:600}
#pick #ohinfo:empty{display:none}
#pick #ohinfo .ic{flex:none;width:16px;height:16px;margin-top:2px}
#pick #ohinfo.on{color:#14803c}
#pick #ohinfo.off{color:#b3261e}
body.night #pick #ohinfo.on{color:#6fe3a0}
body.night #pick #ohinfo.off{color:#ff8f80}
/* ===== END Wersja 628 ===== */
""")
rep('<span id="ver">wersja 627<','<span id="ver">wersja 628<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
