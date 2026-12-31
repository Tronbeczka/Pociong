# Wersja 714: „Co nowego” – wpisy 712–713
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [713,'„Przepisy za granicą” w planerze: adresy oficjalnych stron – naklejki Crit’Air we Francji i zgłoszenia auta w duńskich strefach – można dotknąć'],\n"
    " [712,'Terminy auta: w ustawieniach (Samochód) można wpisać koniec OC i termin przeglądu – aplikacja przypomni 14 dni wcześniej, potem raz dziennie (nie w czasie jazdy)'],\n")
rep('<span id="ver">wersja 713<','<span id="ver">wersja 714<')
open(dst,'w').write(s);print('zapisano',dst)
