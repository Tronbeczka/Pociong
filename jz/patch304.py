# Wersja 304: „Co nowego” – wpisy dla wersji 301–303 (polecenia głosowe: stacja paliw / ładowarka / MOP po drodze, ograniczenie prędkości, przystanki)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [299,""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [303,'Przystanki głosem: „dodaj przystanek Sobótka”, „pomiń przystanek”'],
 [302,'Zapytaj „jakie ograniczenie?” – głos poda ograniczenie prędkości w tym miejscu'],
 [301,'Powiedz „stacja paliw po drodze”, „ładowarka” albo „MOP” – najbliższe miejsce na trasie i przycisk „Dodaj przystanek”'],
 [299,""")
rep('<span id="ver">wersja 303<','<span id="ver">wersja 304<')
open(dst,'w').write(s);print('zapisano',dst)
