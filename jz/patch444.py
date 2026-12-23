# Wersja 444: „Co nowego” – kopia danych w pliku (443)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [443,'Kopia danych w pliku – ulubione miejsca, historię i ustawienia przeniesiesz na inny telefon (Ustawienia → Historia i dane)'],
""")
rep('<span id="ver">wersja 443<','<span id="ver">wersja 444<')
open(dst,'w').write(s);print('zapisano',dst)
