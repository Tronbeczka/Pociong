# Wersja 479: „Co nowego” – wpis 478
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [474,""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [478,'Głosem: „chcę być na 8:00” – po wybraniu celu aplikacja powie, o której wyjechać'],
 [474,""")
rep('<span id="ver">wersja 478<','<span id="ver">wersja 479<')
open(dst,'w').write(s);print('zapisano',dst)
