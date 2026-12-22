# Wersja 383: „Co nowego” – przystanki z ✕ (379), „Szukaj” na klawiaturze w planerze (380), przerwa i zmęczenie głosem (381), zasięg głosem (382);
# w pomocy głosowej przykłady „Jestem zmęczony”, „Ile paliwa zostało?”, „Przystanek na stacji”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [382,'Zapytaj „ile paliwa zostało?” albo „czy starczy paliwa do celu?” – zasięg i stan baku z ustawień paliwa w planerze trasy'],
 [381,'Powiedz „jestem zmęczony” albo „zróbmy przerwę” – najbliższy MOP lub stacja po drodze; „przystanek na stacji” od razu ją dodaje do trasy'],
 [380,'Klawisz „Szukaj” na klawiaturze w planerze i wyszukiwarce wybiera pierwszą podpowiedź adresu'],
 [379,'Przystanek w planerze trasy usuniesz przyciskiem ✕ obok niego – trasa od razu liczy się od nowa'],
""")
rep("['Dodaj przystanek Sobótka','Pomiń przystanek']","['Dodaj przystanek Sobótka','Przystanek na stacji','Pomiń przystanek']")
rep("['Stacja paliw po drodze','Jedź do najbliższej stacji','Ładowarka','Najbliższy MOP','Znajdź nocleg']","['Stacja paliw po drodze','Jedź do najbliższej stacji','Ładowarka','Najbliższy MOP','Jestem zmęczony','Ile paliwa zostało?','Znajdź nocleg']")
rep('<span id="ver">wersja 382<','<span id="ver">wersja 383<')
open(dst,'w').write(s);print('zapisano',dst)
