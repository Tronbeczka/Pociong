# Wersja 291: „Co nowego” – wpisy dla wersji 285–290
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [283,""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [290,'„Przed nami”: godzina przyjazdu przy celu i przystanku'],
 [289,'„Gdzie jestem” – przy wypadku lub awarii: adres, droga, współrzędne i „Zadzwoń 112” (panel zgłoszeń albo polecenie głosowe)'],
 [287,'Poprawniejsza polszczyzna: „około czterystu metrów”, „zjechać drugim zjazdem”, „wjechać na autostradę A4”, „2 nagrody”'],
 [283,""")
rep('<span id="ver">wersja 290<','<span id="ver">wersja 291<')
open(dst,'w').write(s);print('zapisano',dst)
