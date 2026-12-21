# Wersja 314: odmiana liczebników w listach – „1 próbka · 2 zdarzenia” (zgłoszone problemy; dotąd „1 próbek · 2 zdarzeń”),
# „Wczytać kopię ustawień? (3 wpisy: …)” (dotąd „3 wpisów”), „przejechane ulice na mapie (2 pola)” (dotąd „2 pól”),
# a w diagnostyce właściciela: „1 raz”, „2 obszary”, „1 polski głos”, „1 wcześniejsza wypowiedź przepadła”, analiza logu „2 próbki”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""malowanie mapy: '+pts.length+' razy'""","""malowanie mapy: '+plN(pts.length,'raz','razy','razy')""")
rep("""text:'('+Object.keys(j.data).length+' wpisów: miejsca, historia, statystyki'""","""text:'('+plN(Object.keys(j.data).length,'wpis','wpisy','wpisów')+': miejsca, historia, statystyki'""")
rep("""sm.textContent=d.length+' próbek · '+Math.round(dur/60)+' min""","""sm.textContent=plN(d.length,'próbka','próbki','próbek')+' · '+Math.round(dur/60)+' min""")
rep("""(lost.length?' · '+lost.length+' wcześniejszych wypowiedzi przepadło':'')""",
    """(lost.length?' · '+lost.length+' '+plF(lost.length,'wcześniejsza wypowiedź przepadła','wcześniejsze wypowiedzi przepadły','wcześniejszych wypowiedzi przepadło'):'')""")
rep("""L.push('Cała jazda ('+d3Acc.tiles.size+' obszarów): budynków '""","""L.push('Cała jazda ('+plN(d3Acc.tiles.size,'obszar','obszary','obszarów')+'): budynków '""")
rep("""' przejechane ulice na mapie ('+vis.size+' pól)'""","""' przejechane ulice na mapie ('+plN(vis.size,'pole','pola','pól')+')'""")
rep("""L.push('• głosy: '+(pl.length?pl.length+' polskich, używany: '""","""L.push('• głosy: '+(pl.length?plN(pl.length,'polski','polskie','polskich')+', używany: '""")
rep("""o.querySelector('small').textContent=(rep.samples||[]).length+' próbek · '+(rep.events||[]).length+' zdarzeń'""",
    """o.querySelector('small').textContent=plN((rep.samples||[]).length,'próbka','próbki','próbek')+' · '+plN((rep.events||[]).length,'zdarzenie','zdarzenia','zdarzeń')""")
rep('<span id="ver">wersja 313<','<span id="ver">wersja 314<')
open(dst,'w').write(s);print('zapisano',dst)
