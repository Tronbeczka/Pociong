# Wersja 513: „Co nowego” – wpis 512
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [508,""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [512,'„Przed nami”: przy celu podróży także zapas albo spóźnienie względem godziny przyjazdu'],
 [508,""")
rep('<span id="ver">wersja 512<','<span id="ver">wersja 513<')
open(dst,'w').write(s);print('zapisano',dst)
