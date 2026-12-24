# Wersja 487: „Co nowego” – wpisy 485–486
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [482,""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [486,'Głosem także pytanie „czy zdążymy na 8:00?” – w jeździe i w planerze'],
 [485,'Przyjazd na godzinę: w czasie jazdy ostrzeżenie, gdy zaczniemy się spóźniać (np. przez korek)'],
 [482,""")
rep('<span id="ver">wersja 486<','<span id="ver">wersja 487<')
open(dst,'w').write(s);print('zapisano',dst)
