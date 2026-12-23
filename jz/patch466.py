# Wersja 466: głosem – „kiedy najlepiej wyjechać”, „o której wyjechać”, „kiedy ruszyć” w planerze z wyznaczoną trasą: według prognozy trasy
# (rozkład i opóźnienia) – czy przy przejazdach może być wtedy pociąg i czy późniejszy wyjazd je omija („Wyjazd za około 8 minut je omija.”)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  function xWaitV(full){""","""  function xDepV(){   /* Wersja 466: kiedy wyjechać – prognoza trasy w planerze (ta sama co zdanie nad listą przejazdów) */
    const R=route;if(!R||(!window.planPend&&!window.planMap&&!window.preview))return R?'Jesteśmy już w drodze.':'Najpierw wybierz cel – wtedy powiem, kiedy najlepiej wyjechać.';   // podgląd trasy z wybranego startu – też plan
    if(!Array.isArray(R.xs))return 'Sprawdzam jeszcze przejazdy na trasie.';
    if(!R.xs.length)return 'Na trasie nie ma przejazdów kolejowych – możesz jechać od razu.';
    if(!gtfs)return 'Rozkład jazdy jest niedostępny – nie wiem, kiedy pociągi przejadą przez przejazdy na trasie.';
    const dt=planRoute.dt instanceof Date?planRoute.dt:null,o=dt?'Przy wyjeździe o '+dt.toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'})+' ':'Według rozkładu ';
    if(dt&&dt.getTime()>Date.now()+2*3600e3)return 'Prognoza pociągów sięga tylko dwóch godzin naprzód – zapytaj bliżej wyjazdu.';   // jak routeForecast
    if(!R.fcHit)return 'Sprawdzam jeszcze rozkład pociągów.';
    const k=R.fcHit.size;
    if(!k)return dt?o+'na przejazdach nie powinno być pociągów pasażerskich.':'Według rozkładu teraz na przejazdach na trasie nie powinno być pociągów pasażerskich.';
    return o+'możliwy pociąg przy '+(k===1?'jednym przejeździe':(['','','dwóch','trzech','czterech','pięciu','sześciu','siedmiu','ośmiu','dziewięciu','dziesięciu'][k]||k)+' przejazdach')+'.'+(!dt&&R.fcShift?' Wyjazd za około '+Math.round(R.fcShift/60)+' minut je omija.':'')}
  function xWaitV(full){""")
rep("""    }else if(/ile.*przejazd/.test(t)){""","""    }else if(/(?:kiedy|o której|o ktorej)\\s+(?:najlepiej\\s+|mam\\s+|mogę\\s+|moge\\s+|powinienem\\s+|powinnam\\s+)?(?:wyjechać|wyjechac|wyruszyć|wyruszyc|ruszyć|ruszyc|ruszać|ruszac|wyjeżdżamy|wyjezdzamy|wyjeżdżam|wyjezdzam|ruszamy)(?:\\s|$)|najlepsz\\S*\\s+(?:godzin\\S*|por\\S*)\\s+(?:wyjazdu|na\\s+wyjazd)/.test(t)){reply(xDepV())   // Wersja 466
    }else if(/ile.*przejazd/.test(t)){""")
rep("""'Ile do przejazdu?','Czy będę czekać na przejeździe?']""","""'Ile do przejazdu?','Czy będę czekać na przejeździe?','Kiedy najlepiej wyjechać?']""")
rep('<span id="ver">wersja 465<','<span id="ver">wersja 466<')
open(dst,'w').write(s);print('zapisano',dst)
