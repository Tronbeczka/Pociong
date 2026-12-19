# Wersja 292: zwroty do kierowcy bez rodzaju męskiego (aplikacja mówi też do kobiet): „Jedziemy już ponad dwie godziny” (było „Jedzie Pan…”),
# „…gdy tam dojedziemy” („gdy Pan tam dojedzie”), „Jesteś u celu” („Dojechałeś do celu”), „Poza trasą – szukam…” („Zjechałeś z trasy…”),
# „Jesteś na parkingu / na miejscu” („Zaparkowałeś…”, „Dojechałeś na miejsce”), podsumowanie „Jesteś u celu” („Dotarłeś…”),
# „Czekanie na przejazdach: 3 razy…” („Łącznie czekałeś…”), próbka głosu „Tak będą brzmiały komunikaty.” („Tak będę do Pana mówił.”)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""speak('Dzień dobry. Tak będę do Pana mówił.')""","""speak('Dzień dobry. Tak będą brzmiały komunikaty.')""")
rep("""pociąg minie go mniej więcej wtedy, gdy Pan tam dojedzie.""","""pociąg minie go mniej więcej wtedy, gdy tam dojedziemy.""")
rep("""say('rest','Jedzie Pan już ponad dwie godziny. Proszę rozważyć krótki postój.'+where""","""say('rest','Jedziemy już ponad dwie godziny. Proszę rozważyć krótki postój.'+where""")
rep(""" ['rest','Czas na przerwę','Jedzie Pan już ponad dwie godziny. Proszę rozważyć postój.',/^rest$/],""",""" ['rest','Czas na przerwę','Jedziemy już ponad dwie godziny. Proszę rozważyć postój.',/^rest$/],""")
rep(""":'Dojechałeś do celu'+(L?' (po lewej)':R?' (po prawej)':'');ic='arrive';break;""",""":'Jesteś u celu'+(L?' (po lewej)':R?' (po prawej)':'');ic='arrive';break;""")
rep("""then:'Zjechałeś z trasy – szukam najszybszej drogi'};return}""","""then:'Poza trasą – szukam najszybszej drogi'};return}""")
rep("""evToast('🅿️ Zaparkowałeś przy celu','Zapisać miejsce parkowania?'""","""evToast('🅿️ Jesteś na parkingu','Zapisać miejsce parkowania?'""")
rep("""evToast('🅿️ Dojechałeś na miejsce','Zapisać, gdzie zaparkowałeś?'""","""evToast('🅿️ Jesteś na miejscu','Zapisać miejsce parkowania?'""")
rep("""  b.innerHTML='<h3>Dotarłeś do celu</h3>';""","""  b.innerHTML='<h3>Jesteś u celu</h3>';""")
rep("""p.textContent='Łącznie czekałeś '+tot.n+' '+(tot.n===1?'raz':'razy')+', razem '""","""p.textContent='Czekanie na przejazdach: '+tot.n+' '+(tot.n===1?'raz':'razy')+', razem '""")
rep(""" ['arrive','Dojechałeś do celu','Dojechaliśmy do celu.',null],['arriveVia','Dojechałeś do przystanku','Dojechaliśmy do przystanku.',null]""",
    """ ['arrive','Dojazd do celu','Dojechaliśmy do celu.',null],['arriveVia','Dojazd do przystanku','Dojechaliśmy do przystanku.',null]""")
rep("""wałek drogi (dla dojazdu: „Cel podróży” zamiast „Dojechałeś”)""","""wałek drogi (dla dojazdu: „Cel podróży” zamiast „Jesteś u celu”)""")
rep('<span id="ver">wersja 291<','<span id="ver">wersja 292<')
open(dst,'w').write(s);print('zapisano',dst)
