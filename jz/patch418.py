# Wersja 418: „Co nowego” – „Zapisz w ulubionych” w planerze (416)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [416,'W planerze zapiszesz wybrany cel w ulubionych jednym dotknięciem – „Zapisz w ulubionych”'],
""")
rep('<span id="ver">wersja 417<','<span id="ver">wersja 418<')
open(dst,'w').write(s);print('zapisano',dst)
