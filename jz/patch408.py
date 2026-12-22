# Wersja 408: „Co nowego” – trasa od razu po wyborze celu w planerze (407)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [407,'Po wybraniu celu planer od razu pokazuje trasę: czas, przyjazd, trasy do wyboru i przejazdy kolejowe – „Jedź” rusza wybraną'],
""")
rep('<span id="ver">wersja 407<','<span id="ver">wersja 408<')
open(dst,'w').write(s);print('zapisano',dst)
