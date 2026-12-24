# Wersja 523: „Co nowego” – wpis 522
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [519,""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [522,'Głosem także „kiedy dojedziemy?”, „za ile dojedziemy?”, „daleko jeszcze?” i „godzina przyjazdu”'],
 [519,""")
rep('<span id="ver">wersja 522<','<span id="ver">wersja 523<')
open(dst,'w').write(s);print('zapisano',dst)
