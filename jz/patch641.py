# Wersja 641: „Co nowego” – wpisy 635–640
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [640,'Ostatnie cele w wyszukiwarce: godziny otwarcia pod nazwą, np. „otwarte do 20:00”'],\n"
    " [639,'Podgląd miejsca: napis z godzinami otwarcia odświeża się sam (np. o zamknięciu)'],\n"
    " [638,'Komunikat „Cel może być zamknięty, gdy dojedziemy” nie powtarza się po zmianie trasy'],\n"
    " [637,'Ulubione miejsca w wyszukiwarce: pod nazwą „otwarte do 20:00” albo „zamknięte – otwarcie o 08:00”'],\n"
    " [636,'Planer: gdy cel zamknie się w czasie jazdy – „otwarte do 20:00, przyjazd ok. 20:05 – już po zamknięciu”'],\n"
    " [635,'Dotknięcie ikonki stacji, ładowarki albo parkingu na mapie w czasie jazdy – nazwa, odległość, godziny otwarcia i „Dodaj przystanek”'],\n")
rep('<span id="ver">wersja 640<','<span id="ver">wersja 641<')
open(dst,'w').write(s);print('zapisano',dst)
