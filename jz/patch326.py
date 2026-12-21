# Wersja 326: „Co nowego” – wersje 321 i 325
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [325,'Trasa wyznaczona głosem rusza sama po 8 sekundach (odliczanie na „Jedź”) – dotknij planera, aby wybrać inną trasę'],
 [321,'Zrozumiałe błędy wyznaczania trasy, np. „start albo cel jest za daleko od drogi”'],
""")
rep('<span id="ver">wersja 325<','<span id="ver">wersja 326<')
open(dst,'w').write(s);print('zapisano',dst)
