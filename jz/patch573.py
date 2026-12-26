# Wersja 573: „Co nowego” – wpis 572
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [572,'W trakcie wczytywania rozkładu napis u góry pokazuje postęp („wczytuję rozkład jazdy (45%)”) zamiast ostrzeżenia o braku danych'],\n")
rep('<span id="ver">wersja 572<','<span id="ver">wersja 573<')
open(dst,'w').write(s);print('zapisano',dst)
