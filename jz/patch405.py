# Wersja 405: „Co nowego” – godzina przyjazdu i główna droga na kartach tras (400, 401), pogoda i data głosem (403), „jedziemy” i inne nowe
# polecenia (404); w pomocy głosowej „Jedziemy” i „Czy będzie padać?”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [404,'Powiedz „jedziemy”, żeby ruszyć od razu, albo „zatrzymaj nawigację”, „następny skręt”, „gdzie jest stacja”'],
 [403,'Zapytaj „czy będzie padać?” albo „jaki dziś dzień?”'],
 [401,'Karty tras w planerze pokazują główną drogę, np. „przez DK94”'],
 [400,'Karty tras w planerze pokazują godzinę przyjazdu'],
""")
rep("['Co przed nami?','Powtórz','Ile do celu?','Czy są korki?','Pokaż całą trasę','Czy jest szybsza trasa?']","['Jedziemy','Co przed nami?','Powtórz','Ile do celu?','Czy są korki?','Pokaż całą trasę','Czy jest szybsza trasa?','Czy będzie padać?']")
rep('<span id="ver">wersja 404<','<span id="ver">wersja 405<')
open(dst,'w').write(s);print('zapisano',dst)
