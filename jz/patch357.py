# Wersja 357: „Co nowego” – „zamknij” i „tryb HUD” głosem, polecenia ze znakami przestankowymi, odpowiedzi głosem na pytania w okienkach
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [356,'Na pytanie w okienku odpowiedz głosem: „Czy nadal tu jest?” – „tak” albo „już nie ma”, „Zapisać miejsce parkowania?” – „zapisz” albo „nie”'],
 [354,'Polecenia głosowe działają także wtedy, gdy rozpoznawanie mowy dopisze kropkę albo znak zapytania (częste na iPhonie)'],
 [353,'Powiedz „zamknij”, aby zamknąć otwarte okno, np. listę „Przed nami”, albo „tryb HUD”, aby włączyć odbicie na szybie'],
""")
rep('<span id="ver">wersja 356<','<span id="ver">wersja 357<')
open(dst,'w').write(s);print('zapisano',dst)
