# Wersja 520: „Co nowego” – wpisy 518–519
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [515,""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [519,'„Podsumowanie tygodnia”: ile przyjazdów na godzinę było na czas'],
 [518,'Na mecie głosem: „Dojechaliśmy do celu – 8 minut przed czasem”'],
 [515,""")
rep('<span id="ver">wersja 519<','<span id="ver">wersja 520<')
open(dst,'w').write(s);print('zapisano',dst)
