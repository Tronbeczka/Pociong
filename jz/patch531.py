# Wersja 531: pomoc głosowa – przykłady nowych poleceń: „Stop” (przerywa komunikat), „Wznów trasę”, „Objazd”, „Pomniejsz”; nowa grupa
# „Statystyki i dzień”: „Ile dziś przejechaliśmy?”, „Historia przejazdów”, „Osiągnięcia”, „Kiedy zachód słońca?”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("['Głośniej','Ciszej','Wycisz','Wycisz nawigację','Włącz głos','Test ostrzeżenia']",
    "['Głośniej','Ciszej','Stop','Wycisz','Wycisz nawigację','Włącz głos','Test ostrzeżenia']")
rep("['Tryb nocny','Tryb HUD','Widok 2D','Przybliż','Pokaż trasę na mapie','Zamknij','Zakończ trasę','Anuluj']];",
    "['Tryb nocny','Tryb HUD','Widok 2D','Przybliż','Pomniejsz','Pokaż trasę na mapie','Objazd','Wznów trasę','Zamknij','Zakończ trasę','Anuluj'],['Ile dziś przejechaliśmy?','Historia przejazdów','Osiągnięcia','Kiedy zachód słońca?']];   /* Wersja 531 */")
rep("  'Ograniczenia prędkości','Unikanie dróg','Parkowanie','Dźwięk','Mapa i trasa'];   // Wersja 336",
    "  'Ograniczenia prędkości','Unikanie dróg','Parkowanie','Dźwięk','Mapa i trasa','Statystyki i dzień'];   // Wersja 336; 531: „Statystyki i dzień”")
rep('<span id="ver">wersja 530<','<span id="ver">wersja 531<')
open(dst,'w').write(s);print('zapisano',dst)
