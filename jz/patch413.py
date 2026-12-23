# Wersja 413: „Co nowego” – opcje trasy w planerze przeliczają trasę od razu (409)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [409,'Zmiana „Unikaj autostrad”, dróg płatnych albo godziny wyjazdu od razu przelicza trasę widoczną w planerze'],
""")
rep('<span id="ver">wersja 412<','<span id="ver">wersja 413<')
open(dst,'w').write(s);print('zapisano',dst)
