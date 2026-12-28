# Wersja 644: „Co nowego” – wpisy 642–643
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [643,'Podpowiedzi wyszukiwania pokazują odległość od auta – łatwiej wybrać najbliższy sklep czy stację'],\n"
    " [642,'Wyniki wyszukiwania z rodzajem miejsca, np. „apteka · Wrocław”, „ulica · …”, „wieś · …”'],\n")
rep('<span id="ver">wersja 643<','<span id="ver">wersja 644<')
open(dst,'w').write(s);print('zapisano',dst)
