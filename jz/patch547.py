# Wersja 547: pomoc głosowa – przykłady „Co to za miejscowość?”, „Ile do przystanku?”, „Radar opadów”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("['Gdzie jestem?','Kiedy najbliższy pociąg?','Najbliższy przejazd','Jakie przejazdy na trasie?','Ile do przejazdu?','Czy będę czekać na przejeździe?']",
    "['Gdzie jestem?','Co to za miejscowość?','Kiedy najbliższy pociąg?','Najbliższy przejazd','Jakie przejazdy na trasie?','Ile do przejazdu?','Czy będę czekać na przejeździe?']")
rep("['Dodaj przystanek Sobótka','Jedź do Opola przez Brzeg','Przystanek na stacji','Pomiń przystanek']",
    "['Dodaj przystanek Sobótka','Jedź do Opola przez Brzeg','Przystanek na stacji','Ile do przystanku?','Pomiń przystanek']")
rep("'Przybliż','Pomniejsz','Północ u góry','Pokaż trasę na mapie','Objazd','Wznów trasę','Zamknij','Zakończ trasę','Anuluj']",
    "'Przybliż','Pomniejsz','Północ u góry','Radar opadów','Pokaż trasę na mapie','Objazd','Wznów trasę','Zamknij','Zakończ trasę','Anuluj']")
rep('<span id="ver">wersja 546<','<span id="ver">wersja 547<')
open(dst,'w').write(s);print('zapisano',dst)
