# Wersja 577: napis u góry bez powtórzeń – gdy serwer ruchu (TomTom) nie odpowiada, zamiast „brak danych o ruchu · brak danych o korkach”
# zostaje samo „brak danych o ruchu” (jedna przyczyna, krótszy napis w czasie jazdy); osobny napis o korkach („brak danych o korkach”,
# „dane o korkach nieaktualne”) dostaje własne wyjaśnienie po dotknięciu (dotąd ogólne zdanie). Tryb właściciela – bez zmian (pełna diagnostyka).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("route&&ttKey&&bad(ttSt)?(OWNER?'ruch: '+ttSt:'brak danych o ruchu'):'',route&&ttKey&&!off?flNote():'',",
    "route&&ttKey&&bad(ttSt)?(OWNER?'ruch: '+ttSt:'brak danych o ruchu'):'',route&&ttKey&&!off&&(OWNER||!bad(ttSt))?flNote():'',")   # Wersja 577: bez „· brak danych o korkach” obok „brak danych o ruchu”
rep("  if(/brak danych o ruchu/.test(tx))L.push('Dane o korkach są chwilowo niedostępne – trasa jest liczona bez nich.');",
    "  if(/brak danych o ruchu/.test(tx))L.push('Dane o korkach są chwilowo niedostępne – trasa jest liczona bez nich.');\n"
    "  if(/(brak danych|dane) o korkach/.test(tx))L.push('Informacje o korkach na trasie przestały się odświeżać – kolory trasy i czas dojazdu mogą nie uwzględniać obecnego ruchu. Aplikacja ponawia próby.');   /* Wersja 577 */")
rep('<span id="ver">wersja 576<','<span id="ver">wersja 577<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
