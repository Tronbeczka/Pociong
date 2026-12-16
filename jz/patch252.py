# Wersja 252: trasy alternatywne także bez klucza TomTom (serwer tras OSRM, alternatives=true – jak wybór tras w Mapach Google i Waze):
# w planowaniu do 3 tras do wyboru z czasem, długością i liczbą przejazdów kolejowych („Mniej przejazdów”), nowa etykieta „Najkrótsza”.
# Dotąd bez klucza TomTom planer pokazywał tylko jedną trasę. Przy zjeździe z trasy (nowa trasa w czasie jazdy) – jak dotąd jedna trasa.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""async function fetchRoute(a,b,hdg){
  if(ttKey){try{const r=await fetchTT(a,b,hdg);ttSt='trasa OK';return r}catch(e){ttErr=e.message;ttSt='błąd trasy: '+e.message}}
  return fetchRouteOsrm(a,b,hdg);
}""","""async function fetchRoute(a,b,hdg,alt){   // alt: także trasy alternatywne (planowanie; TomTom podaje je zawsze)
  if(ttKey){try{const r=await fetchTT(a,b,hdg);ttSt='trasa OK';return r}catch(e){ttErr=e.message;ttSt='błąd trasy: '+e.message}}
  return fetchRouteOsrm(a,b,hdg,alt);
}""")
rep("""async function fetchRouteOsrm(a,b,hdg){""","""async function fetchRouteOsrm(a,b,hdg,alt){""")
rep("""'?overview=full&geometries=geojson&alternatives=false&steps=true'+(ex?'&exclude='+ex:'');""",
"""'?overview=full&geometries=geojson&alternatives='+(alt&&!viaList.length?'true':'false')+'&steps=true'+(ex?'&exclude='+ex:'');   // Wersja 252: trasy alternatywne (serwer liczy je tylko między dwoma punktami)""")
rep("""  const rt=j.routes[0];
  rt.steps=fixSteps([].concat(...(rt.legs||[]).map(l=>(l.steps||[]).map(x=>({type:x.maneuver.type,mod:x.maneuver.modifier||'',exit:x.maneuver.exit,name:x.name||'',ref:x.ref||'',dest:x.destinations||'',dist:x.distance,dur:x.duration})))));""",
"""  const mapSt=rt=>{rt.steps=fixSteps([].concat(...(rt.legs||[]).map(l=>(l.steps||[]).map(x=>({type:x.maneuver.type,mod:x.maneuver.modifier||'',exit:x.maneuver.exit,name:x.name||'',ref:x.ref||'',dest:x.destinations||'',dist:x.distance,dur:x.duration})))))};
  const rt=j.routes[0];mapSt(rt);""")
rep("""  return rt;
}
function gpsNow(){""","""  // Wersja 252: trasy alternatywne (jak z TomTom: alts – wszystkie trasy, najszybsza pierwsza); pomijamy niemal takie same jak wcześniejsze
  if(alt&&j.routes.length>1){
    const all=[rt];
    for(const x of j.routes.slice(1,3)){if(!x||!x.geometry||!x.geometry.coordinates||x.geometry.coordinates.length<2)continue;
      if(all.some(y=>Math.abs(y.distance-x.distance)<30&&Math.abs(y.duration-x.duration)<20))continue;
      try{mapSt(x);all.push(x)}catch(e){}}
    if(all.length>1){all.sort((u,v)=>u.duration-v.duration);all[0].alts=all;return all[0]}
  }
  return rt;
}
function gpsNow(){""")
rep("""    let r;try{r=await fetchRoute(a,b)}finally""","""    let r;try{r=await fetchRoute(a,b,null,true)}finally""")
# etykieta „Najkrótsza”: wyraźnie krótsza (co najmniej 300 m) od najszybszej, a sama nie najszybsza
rep("""    const tags=(multi?'<em class="tg'+(d<=0?' fast':'')+'">'+(d<=0?'Najszybsza':'+'+d+' min')+'</em>':'')+(fewest===r?'<em class="tg few">Mniej przejazdów</em>':'');""",
"""    const tags=(multi?'<em class="tg'+(d<=0?' fast':'')+'">'+(d<=0?'Najszybsza':'+'+d+' min')+'</em>':'')+(shortest===r&&d>0?'<em class="tg">Najkrótsza</em>':'')+(fewest===r?'<em class="tg few">Mniej przejazdów</em>':'');""")
rep("""  const fewest=known&&cnt.filter(n=>n===minX).length===1&&minX<Math.max(...cnt)?L[cnt.indexOf(minX)]:null;""",
"""  const fewest=known&&cnt.filter(n=>n===minX).length===1&&minX<Math.max(...cnt)?L[cnt.indexOf(minX)]:null;
  const shortest=multi?(()=>{const fr=L.find(x=>x.duration===fast),mn=Math.min(...L.map(x=>x.distance)),c=L.filter(x=>x.distance<mn+50);return c.length===1&&fr&&fr.distance-mn>=300?c[0]:null})():null;   // Wersja 252""")
rep('<span id="ver">wersja 251<','<span id="ver">wersja 252<')
open(dst,'w').write(s);print('zapisano',dst)
