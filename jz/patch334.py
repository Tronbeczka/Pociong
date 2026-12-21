# Wersja 334: polecenia głosowe w nagłych sprawach
# - „najbliższy szpital”, „gdzie jest apteka” – najbliższy szpital (do 30 km) / apteka (do 5 km) z OpenStreetMap: odpowiedź głosem i podpowiedź
#   z „Prowadź” (z trasą także „Dodaj przystanek”); „jedź do najbliższego szpitala / apteki” – od razu trasa (apteka w czasie jazdy – przystanek)
# - „wezwij pomoc”, „zadzwoń na 112 / pogotowie / policję” – karta „Gdzie jestem” z przyciskiem „Zadzwoń 112” (aplikacja sama nie dzwoni)
# (dotąd „Nie rozumiem”, a „jedź do najbliższego szpitala” szukało adresu „najbliższego szpitala”)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
VERB=(r"(?:(?:jedź|jedz|prowadź|prowadz|nawiguj|zawieź|zawiez|zaprowadź|zaprowadz)\s+(?:mnie\s+)?"
      r"|jak\s+(?:dojechać|dojechac|dojadę|dojade|dotrzeć|dotrzec)\s+"
      r"|(?:chcę|chce)\s+(?:jechać|jechac|pojechać|pojechac|dojechać|dojechac|wrócić|wrocic)\s+"
      r"|(?:wyznacz|pokaż|pokaz)\s+(?:mi\s+)?(?:trasę|trase|drogę|droge)\s+"
      r"|(?:trasa|droga|nawigacja)\s+|(?:wracam|wracamy)\s+)")
assert s.count(VERB)>=4
# ikony
rep(""" search:'M10.5 17.5a7 7 0 1 0 0-14 7 7 0 0 0 0 14zM15.6 15.6l4.9 4.9'
};""",""" search:'M10.5 17.5a7 7 0 1 0 0-14 7 7 0 0 0 0 14zM15.6 15.6l4.9 4.9',
 hosp:'M5 3h14a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2zM12 7.5v9M7.5 12h9',
 pill:'M10.83 18.83L18.83 10.83A4 4 0 0 0 13.17 5.17L5.17 13.17A4 4 0 0 0 10.83 18.83zM9.17 9.17l5.66 5.66'
};""")
rep("""['⛽','fuel','info'],['🔌','bolt','info'],['🛣','mop','info']""","""['⛽','fuel','info'],['🔌','bolt','info'],['🛣','mop','info'],['🏥','hosp','info'],['💊','pill','info']""")
rep("""async function pdGoVoice(k){""","""// ---- Wersja 334: najbliższy szpital / apteka (OpenStreetMap, na żądanie) ----
const NB2={hosp:{q:'nwr(around:30000,LA,LO)[amenity=hospital][emergency!=no];',one:'Szpital',v:['🏥 Szpital','Najbliższy szpital','szpitali']},
  pharm:{q:'nwr(around:5000,LA,LO)[amenity=pharmacy];',one:'Apteka',v:['💊 Apteka','Najbliższa apteka','aptek']}};
var nb2C={};
async function nb2Voice(k,go){
  const D=NB2[k],p=(typeof gpsOk!=='undefined'&&gpsOk)||last;if(!p)return 'Nie mam jeszcze pozycji GPS.';
  let C=nb2C[k];
  if(!(C&&Date.now()-C.at<600000&&dist(C.lat,C.lon,p.lat,p.lon)<1000)){
    try{const j=await fetchOverpass('[out:json][timeout:20];('+D.q.replace('LA',p.lat.toFixed(5)).replace('LO',p.lon.toFixed(5))+');out center tags 60;');
      C=nb2C[k]={lat:p.lat,lon:p.lon,at:Date.now(),L:(j.elements||[]).map(e=>{const t=e.tags||{};return {id:e.id,kind:k,lat:e.lat??(e.center&&e.center.lat),lon:e.lon??(e.center&&e.center.lon),name:t.name||''}}).filter(x=>x.lat!=null)}}
    catch(e){return 'Nie udało się pobrać miejsc w pobliżu. Sprawdź połączenie z internetem.'}}
  const A=C.L.map(o=>({o,d:dist(p.lat,p.lon,o.lat,o.lon)})).sort((a,b)=>a.d-b.d);
  if(!A.length)return 'W pobliżu nie ma '+D.v[2]+' na mapie.';
  const it=A[0],nm=it.o.name||D.one,drv=route&&!window.preview&&!window.browse;
  if(go){
    if(drv&&k==='pharm'){if(rerouting)return 'Chwileczkę, wyznaczam trasę.';pdAddStop(it.o,nm);return 'Dodaję przystanek: '+nm+', '+sayDist(it.d)+' stąd.'}
    nbGo(it.o,nm);voiceGo(true);return 'Wyznaczam trasę: '+nm+', '+sayDist(it.d)+' stąd.';
  }
  evToast(D.v[0]+' w pobliżu',nm+' · '+fmtD(it.d)+' stąd',drv?[['Dodaj przystanek',()=>pdAddStop(it.o,nm)],['Prowadź',()=>nbGo(it.o,nm)]]:[['Prowadź',()=>nbGo(it.o,nm)]],15000);
  return (it.o.name?D.v[1]+': '+nm+', ':D.v[1]+' jest ')+sayDist(it.d)+' stąd.';
}
async function pdGoVoice(k){""")
# „jedź do najbliższego szpitala / apteki” – przed ogólnym „jedź do …”
rep("""    }else if((m=t.match(/^"""+VERB+r"""(?:do|na)\s+(.+)/))){""",
    """    }else if((m=t.match(/^"""+VERB+r"""(?:do|na)\s+(?:(?:najbliższ|najblizsz|jakiegoś|jakiegos|jakiejś|jakiejs)\S*\s+)?(szpital\S*|apte\S*|sor)$/))){   // Wersja 334
      reply(await nb2Voice(/^apte/.test(m[1])?'pharm':'hosp',true))
    }else if((m=t.match(/^"""+VERB+r"""(?:do|na)\s+(.+)/))){""")
# pytanie o szpital / aptekę i wezwanie pomocy – po szukaniu parkingu
rep("""    }else if(/(zaparkowa[cć]|znajdź parking""","""    }else if(/(wezwij|wołaj|wolaj) (pomoc|pogotowie|karetkę|karetke|policję|policje|straż|straz)|(zadzwoń|zadzwon|dzwoń|dzwon)\\s+(\\S+\\s+)?(112|pogotowi|policj|straż|straz|alarmow)|^(pomocy|ratunku|sos)$/.test(t)){   // Wersja 334
      const q=showWhere();reply(q?'Pokazuję, gdzie jesteś. Dotknij „Zadzwoń 112”, aby połączyć się z numerem alarmowym.':'Nie mam jeszcze pozycji GPS. W razie potrzeby zadzwoń pod 112.')
    }else if(/(szpital|\\bsor\\b|izb\\S* przyjęć|izb\\S* przyjec)/.test(t)){reply(await nb2Voice('hosp'))   // Wersja 334
    }else if(/(apte)/.test(t)){reply(await nb2Voice('pharm'))
    }else if(/(zaparkowa[cć]|znajdź parking""")
rep("""['Gdzie jestem?','Kiedy najbliższy pociąg?','Najbliższy przejazd']""","""['Gdzie jestem?','Kiedy najbliższy pociąg?','Najbliższy przejazd'],['Najbliższy szpital','Gdzie jest apteka?','Wezwij pomoc']""")
rep('<span id="ver">wersja 333<','<span id="ver">wersja 334<')
open(dst,'w').write(s);print('zapisano',dst)
