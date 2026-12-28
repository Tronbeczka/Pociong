# Wersja 629: „Co nowego” – wpisy 622–628
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [628,'Planer: godziny otwarcia celu w chwili przyjazdu – np. „Cel: zamknięte, gdy dojedziemy – otwarcie jutro o 08:00” (dane z OpenStreetMap)'],\n"
    " [627,'Podgląd miejsca z wyszukiwarki pokazuje godziny otwarcia – „Otwarte do 20:00” albo „Zamknięte – otwarcie o 08:00”'],\n"
    " [626,'„Najbliższa stacja paliw”, apteka, parking i podpowiedź „Zatankuj” omijają miejsca, które będą zamknięte, gdy dojedziemy'],\n"
    " [625,'„Po drodze”: przy stacjach, ładowarkach i parkingach przy celu widać, czy będą otwarte, gdy dojedziemy'],\n"
    " [624,'„W pobliżu”: godziny otwarcia stacji paliw, ładowarek i parkingów – „otwarte do 22:00”, „otwarte całą dobę”'],\n"
    " [623,'Planer: znaczek „Omija strefę” przy trasie, która nie wjeżdża do strefy czystego transportu'],\n"
    " [622,'Granica strefy czystego transportu widoczna także w widoku całej trasy i na oddalonej mapie'],\n")
rep('<span id="ver">wersja 628<','<span id="ver">wersja 629<')
open(dst,'w').write(s);print('zapisano',dst)
