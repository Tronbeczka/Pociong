# Wersja 425: polecenia głosowe – „pokaż trasę na mapie” (dotąd szukało miejsca o nazwie „mapie” i prowadziło tam), „trasa na mapie”;
# w planerze z wyznaczoną trasą „pokaż (całą) trasę” / „pokaż na mapie” otwiera trasę na mapie (dotąd przegląd trasy rysował się pod
# planerem, niewidoczny); przy otwartym planerze w czasie jazdy – planer schowany i cała trasa; na mapie z planera „wróć (do planera)”;
# „otwórz planer”, „zaplanuj trasę”, „nowa trasa”, „zmień cel” – planer (dotąd „Nie rozumiem”); samo „wróć” – jak „wstecz” (dotąd szukało
# miejsca i proponowało jazdę do Wrocławia); „wstecz” / „wróć” mówi, co się stało („Wracam do planera.”, „Wracam do jazdy.” – dotąd zawsze
# „Zamknięte”); przykłady w pomocy głosowej
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    if((m=t.match(/^(?:(?:jedź|jedz|prowadź|prowadz""","""    if(/^(?:(?:pokaż|pokaz|wyświetl|wyswietl|zobacz|zobaczmy)\\s+(?:mi\\s+)?(?:(?:całą|cala|calą)\\s+)?)?(?:trasę|trase|trasa|drogę|droge|droga)\\s+na\\s+(?:mapie|mapę|mape)$/.test(t)||((window.planMap||(route&&window.planPend&&!window.preview&&$('pick').style.display!=='none'))&&/^(?:(?:pokaż|pokaz|wyświetl|wyswietl)\\s+(?:mi\\s+)?)?(?:na\\s+mapie|mapę|mape|mapa)$/.test(t))){   // Wersja 425: trasa na mapie (dotąd „mapie” jako cel podróży)
      reply(routeV())
    }else if(/^(?:(?:otwórz|otworz|pokaż|pokaz)\\s+)?(?:planer|planowanie)(?:\\s+trasy)?$|^(?:zaplanuj|zaplanujmy|wyznacz|wyznaczmy)\\s+(?:(?:nową|nowa)\\s+)?(?:trasę|trase|drogę|droge)$|^(?:nowa|nową)\\s+(?:trasa|trasę|trase)$|^(?:zmień|zmien)\\s+cel$|^(?:wróć|wroc|wracaj|wracamy|powrót|powrot)\\s+do\\s+(?:planera|planowania)$/.test(t)){   // Wersja 425: planer
      if(window.planMap){pkMapClose(true);reply('Wracam do planera.')}else{if(window.browse||window.preview){reply('Najpierw zamknij podgląd.');return}showPlanner();reply('Dokąd jedziemy?')}
    }else if(/^(?:wróć|wroc|powrót|powrot)$/.test(t)){reply(backV())   // Wersja 425: samo „wróć” – jak „wstecz” (dotąd szukało miejsca i proponowało jazdę do Wrocławia)
    }else if((m=t.match(/^(?:(?:jedź|jedz|prowadź|prowadz""")
rep("""      if(!route){reply('Nie ma wyznaczonej trasy');return}   // Wersja 319: także przed ruszeniem (dotąd „Nie ma wyznaczonej trasy”, gdy trasa już była)
      if(window.preview){try{fitFly(false)}catch(e){}reply('Pokazuję całą trasę');return}   // podgląd trasy z wybranego startu
      if(!(ovw&&freeCam))routeOverview();reply(ovw||(panGlide&&panGlide.fly)?'Pokazuję całą trasę':'Nie mogę teraz pokazać całej trasy.')}""","""      reply(routeV())}   // Wersja 425: wspólne z „pokaż trasę na mapie”""")
rep("""      reply(window.backClose&&window.backClose()?'Zamknięte':'Nie ma otwartego okna')""","""      reply(backV())""")
rep("""    [()=>!!window.planMap,()=>pkMapClose(true)],   // Wersja 422: trasa na mapie – z powrotem do planera""","""    [()=>!!window.planMap,()=>pkMapClose(true),0,'Wracam do planera.'],   // Wersja 422: trasa na mapie – z powrotem do planera; 425: odpowiedź głosowa""")
rep("""    [()=>freeCam&&!window.preview&&!window.browse&&!demo&&!!vec&&!!last,()=>recenter()],""","""    [()=>freeCam&&!window.preview&&!window.browse&&!demo&&!!vec&&!!last,()=>recenter(),0,'Wracam do jazdy.'],""")
rep("""if(!p)return false;try{p[1]()}catch(e){}setTimeout(sync,60);return true};""","""if(!p)return false;try{p[1]()}catch(e){}setTimeout(sync,60);return p[3]||true};   /* Wersja 425: odpowiedź głosowa dla wpisu (np. „Wracam do jazdy.”) */""")
rep("""  window.voiceCmd=t=>cmd(t);""","""  function backV(){const r=window.backClose&&window.backClose();return typeof r==='string'?r:r?'Zamknięte':'Nie ma otwartego okna'}   // Wersja 425: „wstecz”, „wróć”
  function routeV(){   /* Wersja 425: „pokaż (całą) trasę (na mapie)” – w planerze z wyznaczoną trasą (przed „Jedź”): trasa na mapie; przy planerze otwartym
     w czasie jazdy: planer schowany i przegląd trasy (dotąd rysował się pod planerem) */
    if(!route)return 'Nie ma wyznaczonej trasy';   // Wersja 319: także przed ruszeniem
    if(window.planMap||window.preview){try{fitFly(false)}catch(e){}return 'Pokazuję całą trasę'}   // podgląd trasy z wybranego startu
    const pk=$('pick'),open=!!pk&&pk.style.display!=='none';
    if(open&&window.planPend){try{$('pkMap').click()}catch(e){}return window.planMap?'Pokazuję trasę na mapie':'Nie mogę teraz pokazać trasy na mapie.'}
    if(open)try{$('pickx').click()}catch(e){}
    if(!(ovw&&freeCam))routeOverview();return ovw||(panGlide&&panGlide.fly)?'Pokazuję całą trasę':'Nie mogę teraz pokazać całej trasy.'}
  window.voiceCmd=t=>cmd(t);""")
rep("""'Jedź do ostatniego celu','Pokaż ulubione','Dodaj do ulubionych'],""","""'Jedź do ostatniego celu','Pokaż ulubione','Dodaj do ulubionych','Otwórz planer'],""")
rep("""'Tryb nocny','Tryb HUD','Widok 2D','Przybliż','Zamknij','Zakończ trasę','Anuluj']];""","""'Tryb nocny','Tryb HUD','Widok 2D','Przybliż','Pokaż trasę na mapie','Zamknij','Zakończ trasę','Anuluj']];""")
rep('<span id="ver">wersja 424<','<span id="ver">wersja 425<')
open(dst,'w').write(s);print('zapisano',dst)
