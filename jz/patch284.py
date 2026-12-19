# Wersja 284: „Co nowego” – wpisy dla wersji 281–283; „ile do celu” (polecenie głosowe): „około 1 minuty” / „… i 1 minuty” zamiast „1 minut”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [280,""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [283,'Szukanie w ustawieniach – np. „bateria” albo „głos” prowadzi prosto do właściwego przełącznika'],
 [282,'Słaba bateria: informacja o trybie oszczędnym, a w czasie jazdy – „Podłącz ładowarkę”'],
 [281,'Lista „Przed nami” i górny pasek wygodne także z czytnikiem ekranu i klawiaturą'],
 [280,""")
rep("""tt=hh?hh+(hh===1?' godziny':' godzin')+(mm?' i '+mm+' minut':''):mins+' minut';   // „około 2 godzin i 5 minut”""",
    """mw=n=>n+(n===1?' minuty':' minut'),tt=hh?hh+(hh===1?' godziny':' godzin')+(mm?' i '+mw(mm):''):mw(mins);   // „około 2 godzin i 5 minut”, „około 1 minuty” (wersja 284)""")
rep('<span id="ver">wersja 283<','<span id="ver">wersja 284<')
open(dst,'w').write(s);print('zapisano',dst)
