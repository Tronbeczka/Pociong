# Wersja 676: „Co nowego” – wpis 675
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [675,'Planer: gdy apteka albo stacja paliw będzie zamknięta, zanim dojedziemy – podpowiedź „Czynna wtedy apteka: … – 1,5 km od celu” z przyciskiem „Prowadź tam”'],\n")
rep('<span id="ver">wersja 675<','<span id="ver">wersja 676<')
open(dst,'w').write(s);print('zapisano',dst)
