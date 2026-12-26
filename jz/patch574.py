# Wersja 574: zrozumiałe komunikaty, gdy serwer zwróci niepoprawne dane zamiast pliku JSON lub zip (np. stronę z błędem). Dotąd w wyszukiwarce,
# planerze i opisie rozkładu jazdy pokazywał się surowy błąd przeglądarki po angielsku („Unexpected token '<', "<!DOCTYPE "... is not valid JSON”,
# „invalid zip data”), a uszkodzony plik rozkładu nie był pobierany ponownie sam (tylko po dotknięciu „Spróbuj ponownie”).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
# 1) wspólny opis błędów sieci: błąd odczytu JSON (Chrome: „… is not valid JSON”, „Unexpected end of JSON input”; Safari: „JSON Parse error: …”;
#    Firefox: „JSON.parse: …”) – po polsku, bez treści technicznej
rep("function netErr(e){const m=String((e&&e.message)||e||'');return /Failed to fetch|",
    "function netErr(e){const m=String((e&&e.message)||e||'');if(/JSON|Unrecognized token/i.test(m))return 'serwer zwrócił niepoprawne dane – spróbuj za chwilę';   /* Wersja 574 */\n  return /Failed to fetch|")
# 2) rozkład jazdy: uszkodzony plik (błąd rozpakowania zip albo JSON) – opis po polsku i ponowne próby jak przy braku połączenia
rep("  }catch(e){const m=String(e&&e.message||e||''),net=/Failed to fetch|NetworkError|Load failed|network|fetch|HTTP|timeout|abort/i.test(m);\n"
    "    st(gtfs?(net?'nie udało się odświeżyć (brak połączenia z serwerem rozkładu) – zostaje poprzedni rozkład, ponowię próbę':'nie udało się odświeżyć ('+m+') – zostaje poprzedni rozkład')\n"
    "         :net?",
    "  }catch(e){const m=String(e&&e.message||e||''),net=/Failed to fetch|NetworkError|Load failed|network|fetch|HTTP|timeout|abort/i.test(m),\n"
    "      bad=!net&&/invalid zip data|unexpected EOF|invalid block type|invalid length\\/literal|invalid distance|unknown compression|JSON|Unrecognized token/i.test(m);   /* Wersja 574: uszkodzony plik z serwera */\n"
    "    st(gtfs?(net?'nie udało się odświeżyć (brak połączenia z serwerem rozkładu) – zostaje poprzedni rozkład, ponowię próbę':bad?'nie udało się odświeżyć (serwer rozkładu zwrócił uszkodzony plik) – zostaje poprzedni rozkład, ponowię próbę':'nie udało się odświeżyć ('+m+') – zostaje poprzedni rozkład')\n"
    "         :bad?'niedostępny – serwer rozkładu zwrócił uszkodzony plik. Bez rozkładu aplikacja nie ostrzeże o pociągach. Ponawiam próby.'\n"
    "         :net?")
rep("    if(net&&!gtfs){ttFails++;ttRetryAt=Date.now()+Math.min(300000,15000*Math.pow(2,Math.min(ttFails,5)-1))*ttK()}   // 15 s, 30 s, 1 min, 2 min, 4 min, potem co 5 min\n"
    "    else if(net&&ttStale)ttRetryAt=Date.now()+300000*ttK()}",
    "    if((net||bad)&&!gtfs){ttFails++;ttRetryAt=Date.now()+Math.min(300000,15000*Math.pow(2,Math.min(ttFails,5)-1))*ttK()}   // 15 s, 30 s, 1 min, 2 min, 4 min, potem co 5 min\n"
    "    else if((net||bad)&&ttStale)ttRetryAt=Date.now()+300000*ttK()}")
rep('<span id="ver">wersja 573<','<span id="ver">wersja 574<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
