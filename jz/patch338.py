# Wersja 338: „Co nowego” – wersja 337
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [337,'Zapytaj „czy są korki?”, „czy są fotoradary?”, „jak szybko jadę?”; powiedz „głośniej” albo „ciszej”'],
""")
rep('<span id="ver">wersja 337<','<span id="ver">wersja 338<')
open(dst,'w').write(s);print('zapisano',dst)
