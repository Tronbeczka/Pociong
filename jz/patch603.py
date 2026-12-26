# Wersja 603: „Co nowego” – wpisy 601–602
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [602,'„Sprawdź telefon przed jazdą” zauważa, gdy telefon ma sieć, ale dane się nie pobierają – i podpowiada, by sprawdzić dane komórkowe dla przeglądarki'],\n"
    " [601,'Przy drugim uruchomieniu aplikacja raz proponuje „Sprawdź telefon przed jazdą”'],\n")
rep('<span id="ver">wersja 602<','<span id="ver">wersja 603<')
open(dst,'w').write(s);print('zapisano',dst)
