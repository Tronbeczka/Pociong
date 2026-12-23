# Wersja 430: „Co nowego” – własne nazwy ulubionych (427), lista przejazdów w planerze (428), przejazdy w widoku całej trasy (429)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [429,'W widoku całej trasy widać wszystkie przejazdy kolejowe na trasie'],
 [428,'W planerze „Lista przejazdów” – przejazdy na trasie po kolei, z rodzajem zabezpieczenia i odległością; dotknięcie pokazuje pociągi'],
 [427,'Ulubionym miejscom nadasz własne nazwy (ołówek na liście ulubionych) – działają też w poleceniach głosowych'],
""")
rep('<span id="ver">wersja 429<','<span id="ver">wersja 430<')
open(dst,'w').write(s);print('zapisano',dst)
