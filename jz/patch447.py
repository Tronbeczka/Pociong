# Wersja 447: „Co nowego” – zapowiedź przejazdów na początku jazdy (445), liczba przejazdów w etykietach tras na mapie (446)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [446,'Na mapie przy trasach do wyboru – także liczba przejazdów kolejowych'],
 [445,'Na początku jazdy aplikacja mówi, ile przejazdów kolejowych jest na trasie i za ile pierwszy'],
""")
rep('<span id="ver">wersja 446<','<span id="ver">wersja 447<')
open(dst,'w').write(s);print('zapisano',dst)
