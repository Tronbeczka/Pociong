# Wersja 473: „Co nowego” – wpis 471
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [468,""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [471,'W planerze („Więcej opcji”) wpiszesz godzinę przyjazdu – aplikacja policzy, o której wyjechać (z 5 min zapasu)'],
 [468,""")
rep('<span id="ver">wersja 472<','<span id="ver">wersja 473<')
open(dst,'w').write(s);print('zapisano',dst)
