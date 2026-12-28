# Wersja 648: „Co nowego” – wpisy 645–647
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [647,'Podgląd miejsca w poziomie: przyciski nie zasłaniają znaku ograniczenia prędkości'],\n"
    " [646,'Podgląd miejsca w poziomie (zwłaszcza przy powiększonym interfejsie): przycisk „Prowadź tutaj” nie chowa się już pod górnym paskiem'],\n"
    " [645,'Od 27 grudnia do 6 stycznia ekran startowy życzy „Szczęśliwego Nowego Roku!”'],\n")
rep('<span id="ver">wersja 647<','<span id="ver">wersja 648<')
open(dst,'w').write(s);print('zapisano',dst)
