# Wersja 569: „Co nowego” – wpis 568
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [568,'Ekran nie zgaśnie w czasie jazdy: blokada wygaszania wraca sama, a na telefonach, które jej nie mają (np. starsze iPhone’y), aplikacja podpowiada, jak ustawić wygaszanie'],\n")
rep('<span id="ver">wersja 568<','<span id="ver">wersja 569<')
open(dst,'w').write(s);print('zapisano',dst)
