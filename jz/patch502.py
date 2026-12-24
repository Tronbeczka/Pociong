# Wersja 502: „Co nowego” – wpis 501
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [498,""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [501,'Głosem także „czy zdążymy?” i „ile mamy zapasu?” – według ustawionej godziny przyjazdu'],
 [498,""")
rep('<span id="ver">wersja 501<','<span id="ver">wersja 502<')
open(dst,'w').write(s);print('zapisano',dst)
