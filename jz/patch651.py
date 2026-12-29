# Wersja 651: „Co nowego” – wpisy 649–650
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [650,'Lista „Przed nami”: przystanek z nazwą, np. „Przystanek: Orlen”, i z dopiskiem, gdy będzie zamknięty, zanim dojedziemy'],\n"
    " [649,'Lista „Przed nami”: przy celu „zamknięte, gdy dojedziemy”, jeśli zamknie się przed przyjazdem'],\n")
rep('<span id="ver">wersja 650<','<span id="ver">wersja 651<')
open(dst,'w').write(s);print('zapisano',dst)
