# Wersja 562: „Co nowego” – wpisy 555–561
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [561,'Mapa i trasa pobrane do jazdy bez internetu są lepiej chronione – aplikacja prosi przeglądarkę o pamięć trwałą'],\n"
    " [560,'Osiągnięcia na szerokim ekranie (poziomo, tablet): karta „Wyzwania dnia” równo z pozostałymi'],\n"
    " [559,'Planer: rzędy przewijane w bok (skróty celów, wygląd auta) łagodnie znikają przy brzegu – widać, że jest ich więcej'],\n"
    " [558,'Nowe w ustawieniach: „Znaki na mapie” – co oznaczają ikony przejazdów, pociągów, fotoradarów, znaków i zgłoszeń'],\n"
    " [557,'Bez zgody na lokalizację planer podpowiada, jak ją włączyć, a po jej włączeniu GPS rusza sam – bez odświeżania strony'],\n"
    " [556,'Bez internetu: wyraźny komunikat „brak internetu” i wyjaśnienie, co wtedy działa; ekran startowy nie czeka już 7 sekund'],\n"
    " [555,'Aplikacja uruchamia się także wtedy, gdy zewnętrzne serwery bibliotek są niedostępne – mapa i rozpakowywanie rozkładu są teraz wbudowane'],\n")
rep('<span id="ver">wersja 561<','<span id="ver">wersja 562<')
open(dst,'w').write(s);print('zapisano',dst)
