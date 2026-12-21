# Wersja 332: tablica przejazdu bez rozkładu jazdy – bez dopisku „najbliższe pociągi (wg rozkładu i opóźnień na żywo)” pod nazwą
# (dotąd obiecywał pociągi, a niżej było „Rozkład jazdy jest niedostępny”)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""<div class="xs">'+kind+tracks+' · najbliższe pociągi (wg rozkładu i opóźnień na żywo)</div>';""",
    """<div class="xs">'+kind+tracks+(L===null?'':' · najbliższe pociągi (wg rozkładu i opóźnień na żywo)')+'</div>';   // Wersja 332: bez rozkładu – bez obietnicy pociągów""")
rep('<span id="ver">wersja 331<','<span id="ver">wersja 332<')
open(dst,'w').write(s);print('zapisano',dst)
