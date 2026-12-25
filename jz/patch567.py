# Wersja 567: „Co nowego” – wpisy 563–566
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [566,'Rozkład jazdy ok. 4 razy mniejszy – ok. 7,5 MB zamiast 29 MB dziennie: mniej danych komórkowych i szybsze wczytywanie'],\n"
    " [565,'Podgląd dojazdu znajomego: przy słabym połączeniu po chwili widać „Brak połączenia”, a nie starą pozycję bez informacji'],\n"
    " [564,'Gdy pamięć przeglądarki nie odpowiada, mapa i rozkład jazdy i tak się wczytują – z internetu'],\n"
    " [563,'Pewniejsze pobieranie rozkładu: zerwane połączenie nie blokuje go do końca jazdy, a w trakcie widać postęp w procentach'],\n")
rep('<span id="ver">wersja 566<','<span id="ver">wersja 567<')
open(dst,'w').write(s);print('zapisano',dst)
