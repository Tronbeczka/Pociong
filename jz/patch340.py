# Wersja 340: ustawienia na wąskim ekranie – strzałka „›” przy długich przyciskach odsunięta od tekstu (dotąd przy 320 px stykała się z tekstem:
# „Zapamiętaj miejsce parkowania›”, „Dodaj aplikację do ekranu głównego›”); tekst zawija się przed strzałką
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""/* ===== END Wersja 336 ===== */""","""/* ===== END Wersja 336 ===== */
/* ===== Wersja 340: odstęp strzałki od tekstu w przyciskach ustawień ===== */
#settings button.sec::after{padding-left:12px;flex:0 0 auto}
/* ===== END Wersja 340 ===== */""")
rep('<span id="ver">wersja 339<','<span id="ver">wersja 340<')
open(dst,'w').write(s);print('zapisano',dst)
