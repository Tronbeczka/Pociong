# Wersja 600: „Co nowego” – wpisy 598–599
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [599,'Gdy telefon nie pozwoli utrzymać włączonego ekranu (np. przy oszczędzaniu baterii), aplikacja mówi o tym przy starcie jazdy i podpowiada, co zrobić'],\n"
    " [598,'iPhone: rada „Blokada automatyczna → Nigdy” z uwagą, że w trybie niskiego zużycia energii to ustawienie jest zablokowane na 30 s'],\n")
rep('<span id="ver">wersja 599<','<span id="ver">wersja 600<')
open(dst,'w').write(s);print('zapisano',dst)
