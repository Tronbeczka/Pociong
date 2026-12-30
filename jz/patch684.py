# Wersja 684: „Co nowego” – wpisy 677–683
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [683,'W czasie jazdy do Czech, na Słowację albo na Węgry: przypomnienie ok. 20 km przed płatną drogą z e-winietą i pozycja „Płatna droga D1” na liście „Przed nami”'],\n"
    " [682,'Planer: gdy trasa prowadzi płatną drogą w Czechach, na Słowacji albo na Węgrzech – informacja, że potrzebna jest e-winieta, z oficjalnymi sklepami'],\n"
    " [681,'Miejsce, które zamyka się w ciągu godziny, ma godziny otwarcia na pomarańczowo – na listach, w wynikach wyszukiwania, w podglądzie i w planerze'],\n"
    " [680,'Godziny otwarcia widać przy większej liczbie miejsc – także przy sklepach otwartych tylko w wybrane niedziele, np. w ostatnią niedzielę miesiąca'],\n"
    " [679,'Wyszukiwarka i pole celu w planerze: pod nazwą sklepu, apteki czy stacji – czy jest teraz otwarte, np. „otwarte do 20:00”'],\n"
    " [678,'Planer z kilkoma trasami: znaczek „Cel zamknięty” przy trasie, którą dojedziemy już po zamknięciu, gdy inna zdąży'],\n"
    " [677,'W czasie jazdy: gdy apteka albo stacja paliw zamknie się, zanim dojedziemy – podpowiedź czynnej w pobliżu i przycisk „Nowy cel”'],\n")
rep('<span id="ver">wersja 683<','<span id="ver">wersja 684<')
open(dst,'w').write(s);print('zapisano',dst)
