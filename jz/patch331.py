# Wersja 331: „Co nowego” – wersja 329
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [329,'Zapytaj „czy jest szybsza trasa?” – aplikacja sprawdzi trasy i w razie potrzeby przełączy na szybszą'],
""")
rep('<span id="ver">wersja 330<','<span id="ver">wersja 331<')
open(dst,'w').write(s);print('zapisano',dst)
