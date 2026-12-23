# Wersja 459: „Co nowego” – wpisy 453, 454, 455, 457, 458 (456 razem z 457)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [451,""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [458,'„Pokaż trasę na mapie” w planerze: u góry liczba przejazdów na tej trasie i możliwe pociągi (dotąd „0 przejazdów kolejowych” w pobliżu)'],
 [457,'Tablica przejazdu – otwarta z listy w planerze, z „Przed nami” albo z mapy – pokazuje, o której tam będziesz, i wyróżnia pociąg, który może być wtedy przy przejeździe'],
 [455,'Głosem: „ile do przejazdu”, „kiedy będę na przejeździe” albo „czy będę czekać na przejeździe” – odległość, godzina i możliwy pociąg według rozkładu'],
 [454,'Na liście przejazdów w planerze – „możliwy pociąg”, gdy według rozkładu pociąg może być przy przejeździe wtedy co Ty'],
 [453,'Lista przejazdów w planerze pokazuje, o której będziesz przy każdym przejeździe'],
 [451,""")
rep('<span id="ver">wersja 458<','<span id="ver">wersja 459<')
open(dst,'w').write(s);print('zapisano',dst)
