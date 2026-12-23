# Wersja 438: „Co nowego” – opcje w planerze (431), głos o przejazdach i autostradach (432), dom i praca w wyszukiwarce (436), historia (437)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [437,'Historia przejazdów pokazuje, ile przejazdów kolejowych było po drodze i jak długo na nich czekano'],
 [436,'W wyszukiwarce na górze listy – „Dom” i „Praca”'],
 [432,'Głosem: „omijaj przejazdy kolejowe” – trasy z mniejszą liczbą przejazdów; „nie unikaj autostrad” działa teraz poprawnie'],
 [431,'„Więcej opcji” w planerze od razu pokazuje włączone opcje, np. „bez autostrad”'],
""")
rep('<span id="ver">wersja 437<','<span id="ver">wersja 438<')
open(dst,'w').write(s);print('zapisano',dst)
