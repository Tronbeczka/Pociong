# Wersja 394: „Co nowego” – dom, praca i ostatnie cele w ustawieniach (391), przystanki w planerze zgodne z trasą (392)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [392,'Osiągnięty przystanek znika z planera – kolejna trasa nie zawraca do niego; przystanek dodany w czasie jazdy widać w planerze'],
 [391,'Ustawienia → Historia i dane: usuń zapisany adres domu lub pracy albo wyczyść ostatnie cele'],
""")
rep('<span id="ver">wersja 393<','<span id="ver">wersja 394<')
open(dst,'w').write(s);print('zapisano',dst)
