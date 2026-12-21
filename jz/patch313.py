# Wersja 313: „Co nowego” – polecenia głosowe z wersji 310
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [305,""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [310,'Więcej poleceń głosowych: „gdzie zaparkować”, „jedź do najbliższej stacji paliw”, „pokaż całą trasę”, „o której dojadę”, „gdzie jest moje auto”'],
 [305,""")
rep('<span id="ver">wersja 312<','<span id="ver">wersja 313<')
open(dst,'w').write(s);print('zapisano',dst)
