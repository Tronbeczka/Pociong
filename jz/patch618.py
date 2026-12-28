# Wersja 618: „Co nowego” – wpisy 615–617
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [617,'Przyciski podglądu miejsca („Prowadź tutaj”, „Zapisz to miejsce”, „Wróć do mojej pozycji”) nie nachodzą już na siebie'],\n"
    " [616,'Podgląd wyszukanego miejsca mówi, gdy leży ono w strefie czystego transportu'],\n"
    " [615,'Na mapie przy granicy strefy czystego transportu jest jej nazwa'],\n")
rep('<span id="ver">wersja 617<','<span id="ver">wersja 618<')
open(dst,'w').write(s);print('zapisano',dst)
