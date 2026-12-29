# Wersja 671: „Co nowego” – wpisy 668–670
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [670,'Po dojechaniu do celu napis „Na miejscu” mówi też, gdy cel jest teraz zamknięty albo zaraz się zamyka, np. „otwarte do 20:00”'],\n"
    " [669,'Planer: przy każdej trasie – także alternatywnej – koszt paliwa, np. „paliwo ok. 58 zł” (gdy w opcjach paliwa jest spalanie i cena)'],\n"
    " [668,'Listy „W pobliżu” i „Po drodze” z włączonym „Ukryj zamknięte” mówią, ile miejsc schowano, np. „Ukryto 5 zamkniętych miejsc”'],\n")
rep('<span id="ver">wersja 670<','<span id="ver">wersja 671<')
open(dst,'w').write(s);print('zapisano',dst)
