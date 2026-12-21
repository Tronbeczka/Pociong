# Wersja 343: „Co nowego” – wersje 341 i 342
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [342,'Zapytaj o miejsce w pobliżu: „gdzie jest najbliższa pizzeria?”, „najbliższy bankomat”, „gdzie jest toaleta?”'],
""")
rep('<span id="ver">wersja 342<','<span id="ver">wersja 343<')
open(dst,'w').write(s);print('zapisano',dst)
