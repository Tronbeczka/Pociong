# Wersja 470: „Co nowego” – wpis 468
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [466,""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [468,'Statystyki przejazdów pokazują rodzaj przejazdu i odległość zamiast współrzędnych – dotknięcie pokazuje przejazd na mapie aplikacji'],
 [466,""")
rep('<span id="ver">wersja 469<','<span id="ver">wersja 470<')
open(dst,'w').write(s);print('zapisano',dst)
