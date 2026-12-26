# Wersja 593: „Co nowego” – wpisy 590–592
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [592,'Tryb HUD bez sygnału GPS: czytelniejszy napis „km/h”'],\n"
    " [591,'„Sprawdź telefon przed jazdą”: stan każdego punktu czytelny także dla czytnika ekranu'],\n"
    " [590,'iPhone z systemem starszym niż iOS 18.4: w aplikacji z ekranu głównego ekran mógł gasnąć w czasie jazdy (błąd systemu) – teraz aplikacja o tym mówi i podpowiada, co ustawić'],\n")
rep('<span id="ver">wersja 592<','<span id="ver">wersja 593<')
open(dst,'w').write(s);print('zapisano',dst)
