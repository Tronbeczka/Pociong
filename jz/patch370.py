# Wersja 370: „Co nowego” – planowanie trasy w poziomie w dwóch kolumnach
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [369,'Telefon w poziomie: po wyznaczeniu trasy czas, odległość i trasy do wyboru widać obok adresów, bez przewijania'],
""")
rep('<span id="ver">wersja 369<','<span id="ver">wersja 370<')
open(dst,'w').write(s);print('zapisano',dst)
