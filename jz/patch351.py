# Wersja 351: „Co nowego” – przycisk „Wstecz”, HUD z ograniczeniem i przyjazdem, telefon w poziomie
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
""","""const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7
 [350,'Telefon w poziomie: ostrzeżenie o pociągu i tryb HUD mieszczą się na ekranie, przegląd trasy pokazuje cel, a w czasie jazdy zostaje przycisk mikrofonu'],
 [349,'Tryb HUD pokazuje ograniczenie prędkości (prędkość na czerwono po jego przekroczeniu) oraz czas i godzinę przyjazdu'],
 [348,'Przycisk „Wstecz” zamyka otwarte okno, np. ustawienia albo wyszukiwarkę, a nie całą aplikację. Aplikację zamyka dopiero drugie „Wstecz”'],
""")
rep('<span id="ver">wersja 350<','<span id="ver">wersja 351<')
open(dst,'w').write(s);print('zapisano',dst)
