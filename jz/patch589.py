# Wersja 589: „Co nowego” – wpisy 587–588
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [588,'W wyjaśnieniu żółtego napisu u góry – przycisk prosto do sprawdzenia telefonu'],\n"
    " [587,'Nowość: „Sprawdź telefon przed jazdą” (Ustawienia → Jazda i bateria) – w jednym miejscu widać, czy działają lokalizacja, ekran, rozkład, opóźnienia, internet, alarm i bateria, a przy problemie – co zrobić'],\n")
rep('<span id="ver">wersja 588<','<span id="ver">wersja 589<')
open(dst,'w').write(s);print('zapisano',dst)
