# Wersja 432: polecenia głosowe – „nie unikaj autostrad”, „nie omijaj dróg płatnych” zezwalają na nie (dotąd włączały unikanie – odwrotnie);
# „omijaj przejazdy kolejowe”, „unikaj przejazdów”, „mniej przejazdów” – opcja „Mniej przejazdów kolejowych” (w planerze z trasą – od razu
# nowa trasa), „nie omijaj przejazdów” / „przejazdy dozwolone” – wyłączona; dotąd „Nie rozumiem”; przykład w pomocy głosowej
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    }else if(/((unikaj|omijaj|omiń|omin|bez|nie chcę|nie chce)\\s+(\\S+\\s+)?autostrad)/.test(t)){reply(await optVoice('mw',true))   // Wersja 333""",
"""    }else if(/nie\\s+(?:unikaj|omijaj|omiń|omin)\\s+(?:\\S+\\s+)?(?:przejazd\\S*|rogat\\S*)|przejazdy\\s+(?:kolejowe\\s+)?(?:dozwolone|są dozwolone|sa dozwolone|mogą być|moga byc)/.test(t)){reply(xOptVoice(false))   // Wersja 432 (przed „omijaj przejazdy”)
    }else if(/(?:unikaj|omijaj|omiń|omin)\\s+(?:\\S+\\s+)?(?:przejazd\\S*|rogat\\S*)|^(?:mniej|jak najmniej)\\s+przejazd\\S*(?:\\s+kolejow\\S*)?$|^bez\\s+przejazd\\S*(?:\\s+kolejow\\S*)?$/.test(t)){reply(xOptVoice(true))   // Wersja 432
    }else if(/nie\\s+(?:unikaj|omijaj|omiń|omin)\\s+(?:\\S+\\s+)?autostrad/.test(t)){reply(await optVoice('mw',false))   // Wersja 432: „nie unikaj autostrad” (dotąd włączało unikanie)
    }else if(/((unikaj|omijaj|omiń|omin|bez|nie chcę|nie chce)\\s+(\\S+\\s+)?autostrad)/.test(t)){reply(await optVoice('mw',true))   // Wersja 333""")
rep("""    }else if(/((unikaj|omijaj|omiń|omin|bez|nie chcę|nie chce)\\s+(\\S+\\s+)?(płatn|platn|opłat|oplat|bramek))/.test(t)){reply(await optVoice('toll',true))""","""    }else if(/nie\\s+(?:unikaj|omijaj|omiń|omin)\\s+(?:\\S+\\s+)?(?:płatn|platn|opłat|oplat|bramek)/.test(t)){reply(await optVoice('toll',false))   // Wersja 432: „nie omijaj dróg płatnych”
    }else if(/((unikaj|omijaj|omiń|omin|bez|nie chcę|nie chce)\\s+(\\S+\\s+)?(płatn|platn|opłat|oplat|bramek))/.test(t)){reply(await optVoice('toll',true))""")
rep("""  function routeV(){""","""  function xOptVoice(on){   // Wersja 432: „omijaj przejazdy kolejowe” – opcja „Mniej przejazdów kolejowych” głosem (jak pole w planerze)
    const el=$('avX'),same=(opts.x===true)===on;if(el&&el.checked!==on){el.checked=on;try{el.onchange()}catch(e){}}
    const lead=on?'Wybieram trasy z mniejszą liczbą przejazdów kolejowych.':'Przejazdy kolejowe nie wpływają na wybór trasy.';
    const pk=$('pick'),open=!!pk&&pk.style.display!=='none';
    if(open&&route&&F.to.pt&&!same)return lead+' Wyznaczam trasę od nowa.';   // planer z trasą: viaReplan liczy ją od razu
    return lead+(same?'':' Dotyczy następnych tras.')}
  function routeV(){""")
rep("""'Unikaj autostrad','Bez dróg płatnych'],""","""'Unikaj autostrad','Bez dróg płatnych','Omijaj przejazdy kolejowe'],""")
rep('<span id="ver">wersja 431<','<span id="ver">wersja 432<')
open(dst,'w').write(s);print('zapisano',dst)
