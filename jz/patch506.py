# Wersja 506: „Co nowego” – wpisy 504–505
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [501,""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [505,'Z godziną przyjazdu: na dolnym pasku godzina przyjazdu zielona, gdy zdążymy, czerwona przy spóźnieniu'],
 [504,'Przyciski ✕ przy godzinie wyjazdu i przyjazdu w „Więcej opcji” – jednym dotknięciem znów „teraz”'],
 [501,""")
rep('<span id="ver">wersja 505<','<span id="ver">wersja 506<')
open(dst,'w').write(s);print('zapisano',dst)
