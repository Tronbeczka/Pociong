# Wersja 367: „Co nowego” – podgląd manewru z listy „Przed nami”, widok 2D/3D głosem; przykład „Widok 2D” w pomocy głosowej
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [366,'Na liście „Przed nami” dotknij manewru – mapa pokaże to skrzyżowanie z góry, a po chwili sama wróci do jazdy'],
 [365,'Powiedz „widok 2D” albo „widok 3D”, żeby zmienić widok mapy'],
""")
rep("['Tryb nocny','Tryb HUD','Przybliż','Zamknij','Zakończ trasę','Anuluj']","['Tryb nocny','Tryb HUD','Widok 2D','Przybliż','Zamknij','Zakończ trasę','Anuluj']")
rep('<span id="ver">wersja 366<','<span id="ver">wersja 367<')
open(dst,'w').write(s);print('zapisano',dst)
