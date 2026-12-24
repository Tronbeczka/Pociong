# Wersja 516: „Co nowego” – wpisy 514–515
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [512,""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [515,'Na mecie i w historii przejazdów – czy zdążyliśmy na godzinę przyjazdu (np. „8 min przed czasem”)'],
 [514,'Pomoc głosowa: nowa grupa „Godzina wyjazdu i przyjazdu” – wszystkie takie polecenia w jednym miejscu'],
 [512,""")
rep('<span id="ver">wersja 515<','<span id="ver">wersja 516<')
open(dst,'w').write(s);print('zapisano',dst)
