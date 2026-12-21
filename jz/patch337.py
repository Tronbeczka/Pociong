# Wersja 337: polecenia głosowe – więcej pytań kierowcy (dotąd „Nie rozumiem”)
# - „czy są korki?”, „korki”, „jaki jest ruch?” – najbliższy korek na trasie, ich liczba i opóźnienie (bez danych o ruchu – mówi o tym)
# - „czy są fotoradary?”, „gdzie fotoradar?” – najbliższy fotoradar / odcinkowy pomiar na trasie z ograniczeniem (bez trasy – przed autem, do 2,5 km)
# - „jak szybko jadę?”, „jaka prędkość?” – prędkość z GPS i ograniczenie, gdy znane; „która godzina?”
# - „głośniej” / „ciszej” – głośność komunikatów o krok (ciszej: wskazówki i komunikaty drogowe; ostrzeżenia o pociągach bez zmian)
# - „co teraz?”, „gdzie skręcam?”, „następny manewr” – jak „powtórz”; „ile kilometrów / minut do celu” – jak „ile do celu”
# - „jaka to ulica?”, „na jakiej jestem drodze?”, „gdzie ja jestem?” – jak „gdzie jestem”; samo „przejazd” – najbliższy przejazd
# - „najbliższa stacja” (bez „paliw”) – stacja paliw (nie dotyczy stacji kolejowej); „zabierz mnie do …” – jak „jedź do …”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
OLDV=r"(?:(?:jedź|jedz|prowadź|prowadz|nawiguj|zawieź|zawiez|zaprowadź|zaprowadz)\s+(?:mnie\s+)?"
NEWV=r"(?:(?:jedź|jedz|prowadź|prowadz|nawiguj|zawieź|zawiez|zaprowadź|zaprowadz|zabierz)\s+(?:mnie\s+)?"
n=s.count(OLDV);assert n==5,n
s=s.replace(OLDV,NEWV)
# funkcje odpowiedzi
rep("""async function fasterAsk(){""","""function jamVoice(){   // Wersja 337: „czy są korki?”
  if(!route||window.preview||window.browse)return 'Nie ma wyznaczonej trasy.';
  if(!route.jam)return 'Brak danych o ruchu na tej trasie.';
  const L=slJams(route),al=route.along||0,dl=route.delay>=120?' Opóźnienie około '+Math.round(route.delay/60)+' minut.':'';
  if(!L.length)return 'Na trasie przed nami nie ma korków.'+dl;
  const j=L[0],m=L.length-1,left='około '+kmSay(j.len,50,1);
  const first=j.al-al<100?'Jedziemy w korku, jeszcze '+left+'.':'Korek za '+kmSay(j.al-al,50)+', na odcinku '+left+'.';
  return first+(m?' Dalej na trasie jeszcze '+(m===1?'jeden korek':plN(m,'korek','korki','korków'))+'.':'')+dl;
}
function camVoice(){   // Wersja 337: „czy są fotoradary?”
  if(!$('camShow').checked)return 'Fotoradary są wyłączone w ustawieniach mapy.';
  const nm=c=>c.avg?'Odcinkowy pomiar prędkości':'Fotoradar',lim=v=>v?', ograniczenie '+v+' '+kmhW(v)+' na godzinę':'';
  if(route&&!window.preview&&!window.browse){
    const L=slCams(route),al=route.along||0;if(!L.length)return 'Na trasie przed nami nie ma fotoradarów.';
    const c=L[0];return nm(c)+' za '+kmSay(c.al-al,50)+lim(c.lim)+'.'+(L.length>1?' Na trasie '+plF(L.length,'jest','są','jest')+' '+plN(L.length,'fotoradar','fotoradary','fotoradarów')+'.':'');
  }
  const p=(typeof gpsOk!=='undefined'&&gpsOk)||last;if(!p)return 'Nie mam jeszcze pozycji GPS.';
  const mv=(p.speed||0)>2&&lastH!=null;let best=null,bd=2500;
  for(const c of cams){if(c.role==='to')continue;const d=dist(p.lat,p.lon,c.lat,c.lon);if(d>=bd)continue;
    if(mv&&(angDiff(bear(p.lat,p.lon,c.lat,c.lon),lastH)>45||(c.dir!=null&&angDiff(c.dir,lastH)>70)))continue;
    bd=d;best=c}
  if(!best)return mv?'Przed nami nie ma fotoradarów.':'W pobliżu nie ma fotoradarów.';
  return nm(best)+(mv?' za '+kmSay(bd,50):' '+kmSay(bd,50)+' stąd')+lim(/^\\d+$/.test(String(best.ms||''))?+best.ms:null)+'.';
}
function speedVoice(){   // Wersja 337: „jak szybko jadę?”
  const p=typeof gpsOk!=='undefined'&&gpsOk;if(!p)return 'Nie mam jeszcze pozycji GPS.';
  const v=Math.round((p.speed||0)*3.6),on=limV!=null&&Date.now()-limShow<10000;
  return (v<3?'Stoimy.':'Jedziemy '+v+' '+kmhW(v)+' na godzinę.')+(on?' Ograniczenie: '+limV+'.':'');
}
function volStep(dir){   // Wersja 337: „głośniej” (wszystkie głośności) / „ciszej” (wskazówki i komunikaty drogowe – ostrzeżenia o pociągach bez zmian)
  let ch=false;
  for(const id of dir>0?['volTrain','volNav','volRoad']:['volNav','volRoad']){const e=$(id);if(!e)continue;
    const v=Math.max(3,Math.min(10,Math.round(+e.value||9)+dir));if(v!==+e.value)ch=true;e.value=v;const f=v/10;
    if(id==='volTrain')volTrain=f;else if(id==='volNav')volNav=f;else volRoad=f;try{localStorage.setItem(id,f)}catch(e){}}
  return ch;
}
async function fasterAsk(){""")
# gałęzie poleceń
rep("""    }else if(/(gdzie jestem|gdzie jesteśmy|gdzie jestesmy|moja lokalizacja|moja pozycja|gdzie się znajduję|gdzie sie znajduje)/.test(t)){""",
    """    }else if(/(gdzie jestem|gdzie ja jestem|gdzie jesteśmy|gdzie jestesmy|moja lokalizacja|moja pozycja|gdzie się znajduję|gdzie sie znajduje|jaka to (ulica|droga)|co to za (ulica|droga)|jak się nazywa ta (ulica|droga)|jak sie nazywa ta (ulica|droga)|na jakiej (jestem |jesteśmy |jestesmy |jedziemy )?(drodze|ulicy))/.test(t)){""")
rep("""    }else if(/(stacj\\w* (paliw|benzyn)|zatankowa|tankowa|benzyn|paliw|ładowar|ladowar|naładowa|naladowa|\\bmop\\b|mopy|mopie|miejsc\\w* obsługi|miejsc\\w* obslugi)/.test(t)&&!/(^|\\s)(ile|zostało|zostalo|zasięg|zasieg)(\\s|$)/.test(t)){""",
    """    }else if(/(stacj\\w* (paliw|benzyn)|zatankowa|tankowa|benzyn|paliw|ładowar|ladowar|naładowa|naladowa|\\bmop\\b|mopy|mopie|miejsc\\w* obsługi|miejsc\\w* obslugi|najbliższ\\S* stacj|najblizsz\\S* stacj|^stacja$)/.test(t)&&!/(^|\\s)(ile|zostało|zostalo|zasięg|zasieg)(\\s|$)/.test(t)&&!/(kolej|pkp|pociąg|pociag|dworzec|metra)/.test(t)){""")
rep("""      reply(on?'Ograniczenie prędkości: '+limV+' kilometrów na godzinę'+(limImp?', ogólne dla tego typu drogi.':'.'):'Nie znam ograniczenia prędkości w tym miejscu.')
""","""      reply(on?'Ograniczenie prędkości: '+limV+' kilometrów na godzinę'+(limImp?', ogólne dla tego typu drogi.':'.'):'Nie znam ograniczenia prędkości w tym miejscu.')
    }else if(/(jak szybko jad|z jaką prędkością|z jaka predkoscia|jaka (jest )?(moja |nasza )?prędkość|jaka (jest )?(moja |nasza )?predkosc|^prędkość$|^predkosc$)/.test(t)){reply(speedVoice())   // Wersja 337
    }else if(/((któr|ktor)\\S* (jest )?godzin|jaka (jest )?godzina|^godzina$)/.test(t)){reply('Jest '+new Date().toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'})+'.')
    }else if(/(fotoradar|odcinkow\\S* pomiar|kamer\\S* (prędkości|predkosci)|\\bradar)/.test(t)&&!/(pogod|opad|deszcz|burz)/.test(t)){reply(camVoice())
    }else if(/^(głośniej|glosniej|podgłoś|podglos|zwiększ głośność|zwieksz glosnosc|głośniej proszę|glosniej prosze)$/.test(t)){const ok=volStep(1);show(ok?'Głośniej':'Głośność jest już największa');speak.force=true;speak(ok?'Głośniej.':'Głośność jest już największa. Możesz zwiększyć głośność multimediów w telefonie.',volNav);speak.force=false
    }else if(/^(ciszej|przycisz|zmniejsz głośność|zmniejsz glosnosc|ciszej proszę|ciszej prosze)$/.test(t)){const ok=volStep(-1);show(ok?'Ciszej':'Głośność jest już najmniejsza');speak.force=true;speak(ok?'Ciszej.':'Głośność jest już najmniejsza. Możesz wyciszyć wskazówki: powiedz „wycisz nawigację”.',volNav);speak.force=false
""")
rep("""    }else if(/(powtórz|powtorz|jeszcze raz)/.test(t)){""","""    }else if(/(powtórz|powtorz|jeszcze raz|następny manewr|nastepny manewr|co teraz|gdzie (teraz )?(skręcam|skrecam|skręcić|skrecic)|kiedy (skręcam|skrecam|skręcić|skrecic)|gdzie (mam )?(jechać|jechac)|którędy|ktoredy)/.test(t)){""")
rep("""    }else if(/(ile do celu|jak daleko|kiedy dojad|""","""    }else if(/(ile (\\S+ )?do celu|jak daleko|kiedy dojad|""")
rep("""    }else if(/(następny przejazd|nastepny przejazd|najbliższy przejazd|najblizszy przejazd|przejazd kolejowy)/.test(t)){""",
    """    }else if(/(następny przejazd|nastepny przejazd|najbliższy przejazd|najblizszy przejazd|przejazd kolejowy|^przejazd$|^przejazdy$|gdzie (jest )?przejazd)/.test(t)){""")
# korki – przed „ile do celu”, po „czy jest szybsza trasa”
rep("""    }else if(/(ile (\\S+ )?do celu|jak daleko|kiedy dojad|""","""    }else if(/(korek|korki|korków|korkow|zator|natężeni\\S* ruchu|nateżeni\\S* ruchu|jaki (jest )?ruch|jak (jest )?(z )?ruchem)/.test(t)){reply(jamVoice())   // Wersja 337
    }else if(/(ile (\\S+ )?do celu|jak daleko|kiedy dojad|""")
# przykłady
rep("""['Co przed nami?','Powtórz','Ile do celu?','Pokaż całą trasę','Czy jest szybsza trasa?']""","""['Co przed nami?','Powtórz','Ile do celu?','Czy są korki?','Pokaż całą trasę','Czy jest szybsza trasa?']""")
rep("""['Jakie ograniczenie?','Ile mogę jechać?']""","""['Jakie ograniczenie?','Jak szybko jadę?','Czy są fotoradary?']""")
rep("""['Wycisz','Wycisz nawigację','Włącz głos']""","""['Głośniej','Ciszej','Wycisz','Wycisz nawigację','Włącz głos']""")
rep('<span id="ver">wersja 336<','<span id="ver">wersja 337<')
open(dst,'w').write(s);print('zapisano',dst)
