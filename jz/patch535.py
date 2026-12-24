# Wersja 535: „Co nowego” – wpisy 524, 526–530, 533
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [533,'Głosem: „jak daleko do Krakowa?”, „ile do domu?” – odległość do wskazanego miejsca'],\n"
    " [530,'Głosem: „ile dziś przejechaliśmy?”, „statystyki”, „osiągnięcia”, „historia przejazdów”'],\n"
    " [529,'Głosem: „kiedy zachód słońca?”, „kiedy się ściemni?”, „wschód słońca”'],\n"
    " [528,'Głosem: „wznów trasę” – przerwana trasa także po zniknięciu okienka; „ostatni cel”'],\n"
    " [527,'Głosem: „objazd”, „zmień trasę”, „powiększ”, „pomniejsz”, „stop nawigacja”'],\n"
    " [526,'Głosem: „zatankuj”, „do domu”, „jak szybko jedziemy?”, „jak długo jeszcze?”'],\n"
    " [524,'Głosem: „stop” przerywa komunikat, „włącz dźwięk”, „pokaż mapę” zamyka okna'],\n")
rep('<span id="ver">wersja 534<','<span id="ver">wersja 535<')
open(dst,'w').write(s);print('zapisano',dst)
