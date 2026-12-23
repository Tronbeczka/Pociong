# Wersja 409: zmiana opcji trasy w planerze („Unikaj”: autostrad, dróg płatnych, promów, przejazdów; godzina wyjazdu), gdy w planerze widać
# wyznaczoną trasę, od razu liczy ją od nowa (karty tras, czas i przyjazd się zmieniają); dotąd zmiana działała dopiero po „Jedź”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""['avMw','avToll','avFer','avX'].forEach(id=>$(id).onchange=()=>{opts.mw=$('avMw').checked;opts.toll=$('avToll').checked;opts.fer=$('avFer').checked;opts.x=$('avX').checked;try{localStorage.setItem('opts',JSON.stringify(opts))}catch(e){}});""",
"""['avMw','avToll','avFer','avX'].forEach(id=>$(id).onchange=()=>{opts.mw=$('avMw').checked;opts.toll=$('avToll').checked;opts.fer=$('avFer').checked;opts.x=$('avX').checked;try{localStorage.setItem('opts',JSON.stringify(opts))}catch(e){}
  try{if(window.viaReplan)window.viaReplan()}catch(e){}});   // Wersja 409: trasa w planerze od razu z nowymi opcjami
$('dep').addEventListener('change',()=>{try{if(window.viaReplan)window.viaReplan()}catch(e){}});   // Wersja 409: i z nową godziną wyjazdu""")
rep('<span id="ver">wersja 408<','<span id="ver">wersja 409<')
open(dst,'w').write(s);print('zapisano',dst)
