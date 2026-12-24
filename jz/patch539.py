# Wersja 539: „Co nowego” – wpisy 536 i 538
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [538,'„Zaparkowane auto” w wyszukiwarce z dniem, gdy nie dziś – np. „wczoraj 20:40”'],\n"
    " [536,'W wyszukiwarce odległość do ulubionych miejsc, domu, pracy, zaparkowanego auta i ostatnich celów'],\n")
rep('<span id="ver">wersja 538<','<span id="ver">wersja 539<')
open(dst,'w').write(s);print('zapisano',dst)
