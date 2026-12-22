# Wersja 374: „Co nowego” – ustawienia i zgłoszenia w poziomie, „Wstecz” wraca do widoku jazdy
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [373,'Telefon w poziomie: ustawienia w dwóch kolumnach, a panel „Zgłoś zdarzenie” mieści się cały, bez przewijania'],
 [372,'„Wstecz” przy przesuniętej mapie, w widoku całej trasy albo w podglądzie skrzyżowania wraca do widoku jazdy'],
""")
rep('<span id="ver">wersja 373<','<span id="ver">wersja 374<')
open(dst,'w').write(s);print('zapisano',dst)
