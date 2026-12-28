# Wersja 634: „Co nowego” – wpisy 630–633
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [633,'W czasie jazdy: komunikat, gdy cel zamknie się, zanim dojedziemy (np. przez korek)'],\n"
    " [632,'Ulubione, ostatnie cele i miejsca z list „W pobliżu” i „Po drodze” – godziny otwarcia w podglądzie miejsca i w planerze'],\n"
    " [631,'Ładowarki na listach „W pobliżu” i „Po drodze”: złącza i moc, np. „CCS, Type 2 · do 150 kW”'],\n"
    " [630,'„W pobliżu”: także apteki – z godzinami otwarcia i przyciskiem „Prowadź”'],\n")
rep('<span id="ver">wersja 633<','<span id="ver">wersja 634<')
open(dst,'w').write(s);print('zapisano',dst)
