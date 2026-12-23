# Wersja 442: „Co nowego” – historia przejazdów: cel do ponownej jazdy (441), czyszczenie historii (439)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [441,'Z historii przejazdów pojedziesz znowu do tego samego celu – dotknij podróży'],
 [439,'W ustawieniach („Historia i dane”) wyczyścisz historię przejazdów'],
""")
rep('<span id="ver">wersja 441<','<span id="ver">wersja 442<')
open(dst,'w').write(s);print('zapisano',dst)
