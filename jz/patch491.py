# Wersja 491: „Co nowego” – wpisy 488 i 490
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [486,""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [490,'Głosem: „o której wyjechać, żeby być na 8:00?” – odpowiedź z godziną wyjazdu'],
 [488,'Plan na jutro: „Wyjedź jutro o 7:34”, „przyjazd jutro 8:00”; głosem „chcę być jutro na 8:00”'],
 [486,""")
rep('<span id="ver">wersja 490<','<span id="ver">wersja 491<')
open(dst,'w').write(s);print('zapisano',dst)
