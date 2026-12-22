# Wersja 361: „Co nowego” – mniej pamięci w długiej jeździe
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [360,'Długa jazda zużywa dużo mniej pamięci telefonu – dotąd pamięć rosła z każdym przejechanym odcinkiem'],
""")
rep('<span id="ver">wersja 360<','<span id="ver">wersja 361<')
open(dst,'w').write(s);print('zapisano',dst)
