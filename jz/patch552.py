# Wersja 552: odcinki płatne na trasie – z danych serwera tras (OSRM: klasa „toll” na skrzyżowaniach kroku) długość płatnych odcinków;
# w planerze „· odcinki płatne: ok. 42 km”, na liście tras do wyboru znaczek „Opłaty”, głosem „czy trasa jest płatna?” / „czy są opłaty?”
# (bez danych – np. trasa z TomTom – bez informacji)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("  const mapSt=rt=>{rt.steps=fixSteps([].concat(...(rt.legs||[]).map(l=>(l.steps||[]).map(x=>({type:x.maneuver.type,mod:x.maneuver.modifier||'',exit:x.maneuver.exit,name:x.name||'',ref:x.ref||'',dest:x.destinations||'',dist:x.distance,dur:x.duration})))))};",
    "  const tlOf=x=>{const I=x.intersections;if(!Array.isArray(I)||!I.length)return null;return I.filter(i=>i&&Array.isArray(i.classes)&&i.classes.includes('toll')).length/I.length};   /* Wersja 552: część kroku po drodze płatnej */\n"
    "  const mapSt=rt=>{rt.steps=fixSteps([].concat(...(rt.legs||[]).map(l=>(l.steps||[]).map(x=>({type:x.maneuver.type,mod:x.maneuver.modifier||'',exit:x.maneuver.exit,name:x.name||'',ref:x.ref||'',dest:x.destinations||'',dist:x.distance,dur:x.duration,tl:tlOf(x)})))));rt.tollKm=tollKmOf(rt.steps)};")
rep("function setRoute(coords,dur,steps,jam,delay,inc){",
    "function tollKmOf(st){return Array.isArray(st)&&st.some(x=>x&&x.tl!=null)?st.reduce((a,x)=>a+((x&&x.tl)||0)*((x&&x.dist)||0),0)/1000:null}   /* Wersja 552: km dróg płatnych (null – brak danych) */\n"
    "function setRoute(coords,dur,steps,jam,delay,inc){")
rep("  let o=0;route.steps=(steps||[]).map(x=>{const y={...x,off:o};o+=x.dist;return y});\n",
    "  let o=0;route.steps=(steps||[]).map(x=>{const y={...x,off:o};o+=x.dist;return y});route.tollKm=tollKmOf(route.steps);   /* 552 */\n")
rep("(r.traffic?(r.delay>=120?' · korki +'+Math.round(r.delay/60)+' min':' · bez korków'):",
    "(r.tollKm>=1?' · odcinki płatne: ok. '+Math.round(r.tollKm)+' km':'')+(r.traffic?(r.delay>=120?' · korki +'+Math.round(r.delay/60)+' min':' · bez korków'):")
rep("+(fewest===r?'<em class=\"tg few\">Mniej przejazdów</em>':'');",
    "+(fewest===r?'<em class=\"tg few\">Mniej przejazdów</em>':'')+(r.tollKm>=1?'<em class=\"tg toll\" title=\"Odcinki płatne: ok. '+Math.round(r.tollKm)+' km\">Opłaty</em>':'');   /* 552 */")
rep("body.night #pick .alt .tg.fast{background:#173a27;color:#6fe3a0}",
    "body.night #pick .alt .tg.fast{background:#173a27;color:#6fe3a0}\n"
    ":is(body,body.night) #pick #altlist .alt .tg.toll{background:#fff1cc;color:#7a4f00}   /* Wersja 552 */\n"
    "body.night #pick #altlist .alt .tg.toll{background:#3a2e10;color:#f3c35a}")
rep("    }else if(/(komisariat|posterun\\S* policji|komend\\S* policji|(?:gdzie|najbliższ\\S*|najblizsz\\S*)\\s+(?:jest\\s+)?(?:policj|posterun|komend))/.test(t)){reply(await nb2Voice('police'))   /* Wersja 549 */",
    "    }else if(/(komisariat|posterun\\S* policji|komend\\S* policji|(?:gdzie|najbliższ\\S*|najblizsz\\S*)\\s+(?:jest\\s+)?(?:policj|posterun|komend))/.test(t)){reply(await nb2Voice('police'))   /* Wersja 549 */\n"
    "    }else if(/^czy\\s+(?:(?:ta|ta\\s+)?(?:trasa|droga)\\s+(?:jest\\s+)?(?:płatna|platna)|(?:są|sa|będą|beda)\\s+(?:jakieś\\s+|jakies\\s+)?(?:opłaty|oplaty|bramki)|(?:płacimy|placimy|zapłacimy|zaplacimy|trzeba\\s+(?:płacić|placic|zapłacić|zaplacic))(?:\\s+za\\s+(?:autostradę|autostrade|drogę|droge|przejazd))?)(?:\\s+na\\s+(?:trasie|tej\\s+trasie))?$/.test(t)){   /* Wersja 552 */\n"
    "      const R=route||planRoute.r,k=R?R.tollKm:null;reply(!R?'Nie ma wyznaczonej trasy':k==null?'Nie mam danych o opłatach na tej trasie.':k>=1?'Na trasie są odcinki płatne – około '+(Math.round(k)===1?'1 kilometra':Math.round(k)+' kilometrów')+'.':'Na trasie nie ma odcinków płatnych.')")
rep("['Unikaj autostrad','Bez dróg płatnych','Omijaj przejazdy kolejowe']","['Unikaj autostrad','Bez dróg płatnych','Czy trasa jest płatna?','Omijaj przejazdy kolejowe']")
rep('<span id="ver">wersja 551<','<span id="ver">wersja 552<')
open(dst,'w').write(s);print('zapisano',dst)
