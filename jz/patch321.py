# Wersja 321: zrozumiałe błędy wyznaczania trasy – zamiast „Błąd: serwer tras: HTTP 400” / „nie znaleziono trasy (NoRoute)”:
# „start albo cel jest za daleko od drogi – wybierz punkt bliżej ulicy” (NoSegment), „nie ma drogi dojazdu między tymi miejscami” (NoRoute),
# przeciążony serwer (HTTP 429) – „brak połączenia … albo serwer nie odpowiada – spróbuj za chwilę” jak przy błędzie sieci
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    if(!r.ok)throw new Error('serwer tras: HTTP '+r.status);""",
    """    if(!r.ok){let c='';try{c=(await r.json()).code||''}catch(e){}throw new Error(rtErr(c)||'serwer tras: HTTP '+r.status)}   // Wersja 321: kod błędu z odpowiedzi serwera""")
rep("""  if(j.code!=='Ok'||!j.routes||!j.routes[0])throw new Error('nie znaleziono trasy ('+(j.code||'brak odpowiedzi')+')');""",
    """  if(j.code!=='Ok'||!j.routes||!j.routes[0])throw new Error(rtErr(j.code)||'nie znaleziono trasy ('+(j.code||'brak odpowiedzi')+')');""")
rep("""function netErr(e){const m=String((e&&e.message)||e||'');return /Failed to fetch|NetworkError|Load failed|network|fetch|HTTP\\s?5\\d\\d|timeout|abort/i.test(m)?""",
    """function rtErr(c){return c==='NoSegment'?'start albo cel jest za daleko od drogi – wybierz punkt bliżej ulicy':c==='NoRoute'?'nie ma drogi dojazdu między tymi miejscami':c==='TooBig'?'za dużo przystanków na jednej trasie':''}   // Wersja 321: kody błędów serwera tras (OSRM)
function netErr(e){const m=String((e&&e.message)||e||'');return /Failed to fetch|NetworkError|Load failed|network|fetch|HTTP\\s?(5\\d\\d|429)|timeout|abort/i.test(m)?""")
rep('<span id="ver">wersja 320<','<span id="ver">wersja 321<')
open(dst,'w').write(s);print('zapisano',dst)
