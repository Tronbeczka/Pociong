# Wersja 426: „Co nowego” – trasa na mapie z planera przed ruszeniem (422–424) i polecenia głosowe (425)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [425,'Głosem: „pokaż trasę na mapie”, „otwórz planer”, „wróć do planera”'],
 [422,'W planerze „Pokaż trasę na mapie” – cała trasa i trasy do wyboru na mapie, zanim ruszysz; inną trasę wybierzesz dotknięciem'],
""")
rep('<span id="ver">wersja 425<','<span id="ver">wersja 426<')
open(dst,'w').write(s);print('zapisano',dst)
