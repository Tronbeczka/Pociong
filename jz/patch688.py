# Wersja 688: „Co nowego” – wpisy 685–687
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [687,'Ograniczenia prędkości za granicą: znak z prawidłowym limitem także tam, gdzie mapa podaje go jako „obszar zabudowany” czy „autostrada” danego kraju; na niemieckiej autostradzie bez limitu – bez znaku'],\n"
    " [686,'Karty tras w planerze: znaczek „E-winieta” przy trasie z płatną drogą w Czechach, na Słowacji albo na Węgrzech; „Opłaty” – za inne płatne odcinki'],\n"
    " [685,'Informacja o e-winiecie ma przycisk „Trasa bez dróg płatnych” – jednym dotknięciem trasa omijająca płatne drogi'],\n")
rep('<span id="ver">wersja 687<','<span id="ver">wersja 688<')
open(dst,'w').write(s);print('zapisano',dst)
