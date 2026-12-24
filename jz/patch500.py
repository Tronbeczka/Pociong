# Wersja 500: „Co nowego” – wpisy 496 i 498
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [493,""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [498,'„Ile do celu?” w czasie jazdy z godziną przyjazdu – także zapas albo spóźnienie'],
 [496,'„Kiedy najlepiej wyjechać?” przy przyjeździe na godzinę – najpierw, o której wyjechać'],
 [493,""")
rep('<span id="ver">wersja 499<','<span id="ver">wersja 500<')
open(dst,'w').write(s);print('zapisano',dst)
