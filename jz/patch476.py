# Wersja 476: „Co nowego” – wpis 474
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [471,""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [474,'Z godziną wyjazdu albo przyjazdu ustawioną w planerze także dolny pasek i pytanie „ile do celu” podają przyjazd od tej godziny'],
 [471,""")
rep('<span id="ver">wersja 475<','<span id="ver">wersja 476<')
open(dst,'w').write(s);print('zapisano',dst)
