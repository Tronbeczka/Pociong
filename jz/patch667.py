# Wersja 667: „Co nowego” – wpisy 660–666
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [666,'Po dojechaniu do celu podsumowanie podaje też paliwo (energię) i koszt przejazdu – szacunkowo, ze spalania i ceny z opcji paliwa'],\n"
    " [665,'Planer: paliwo (albo energia) na trasę i koszt – np. „na trasę ok. 9,0 l (ok. 56 zł)”; cenę wpisuje się w „Więcej opcji → Paliwo”'],\n"
    " [664,'Przy większym rozmiarze interfejsu (Ustawienia → Wygląd i mapa) okna z pytaniami, godzinami otwarcia i „Co nowego” też są większe'],\n"
    " [663,'Okno „Godziny otwarcia” z przyciskiem „Zadzwoń”, gdy w OpenStreetMap jest numer telefonu miejsca'],\n"
    " [662,'Planer: przystanek po drodze z godzinami otwarcia – np. „Przystanek Apteka: zamknięte, gdy dojedziemy”; dotknięcie pokazuje cały tydzień'],\n"
    " [661,'Mapa w czasie jazdy: ikonka stacji, ładowarki albo parkingu jest przygaszona, gdy miejsce będzie zamknięte, zanim dojedziemy'],\n"
    " [660,'W święto listy „W pobliżu”, „Po drodze”, ulubione i ostatnie cele mówią „święto – godziny niepewne”, gdy w OpenStreetMap nie ma godzin na święta'],\n")
rep('<span id="ver">wersja 666<','<span id="ver">wersja 667<')
open(dst,'w').write(s);print('zapisano',dst)
