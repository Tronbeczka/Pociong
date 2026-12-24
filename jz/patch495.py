# Wersja 495: „Co nowego” – wpisy 492–493
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [490,""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [493,'Gdy minie zaplanowana godzina wyjazdu, planer sam liczy trasę i prognozę od teraz'],
 [492,'Głosem godzina wyjazdu: „wyjazd o 7:30”, „wyjazd za 20 minut”, „wyjazd teraz”'],
 [490,""")
rep('<span id="ver">wersja 494<','<span id="ver">wersja 495<')
open(dst,'w').write(s);print('zapisano',dst)
