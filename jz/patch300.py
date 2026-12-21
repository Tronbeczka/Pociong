# Wersja 300: „Co nowego” – wpisy dla wersji 294–299
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [290,""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [299,'„Gdzie jestem” przy przejeździe kolejowym – od razu „Awaria przejazdu lub auto na torach” (112 i numer z naklejki)'],
 [295,'Polecenia głosowe: powiedz „pomoc”, aby zobaczyć przykłady (są też w ustawieniach „Głos i dźwięk”)'],
 [294,'Przy fotoradarze i odcinkowym pomiarze głos podaje ograniczenie prędkości'],
 [290,""")
rep('<span id="ver">wersja 299<','<span id="ver">wersja 300<')
open(dst,'w').write(s);print('zapisano',dst)
