# Wersja 614: „Co nowego” – wpisy 609–613 (strefy czystego transportu; propozycje trasy po jej zakończeniu)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [613,'Po zakończeniu trasy znikają nieaktualne propozycje „Dodaj przystanek” i „Wróć do przystanku”'],\n"
    " [612,'Lista „Przed nami” pokazuje wjazd do strefy czystego transportu'],\n"
    " [611,'Granica strefy czystego transportu na mapie – przerywana zielona linia'],\n"
    " [610,'W czasie jazdy po trasie: komunikat ok. 800 m przed wjazdem do strefy czystego transportu'],\n"
    " [609,'Strefy czystego transportu (Warszawa, Kraków, Szczecin, Katowice – według OpenStreetMap): planer pokazuje, czy trasa wjeżdża do strefy, i link do zasad miasta'],\n")
rep('<span id="ver">wersja 613<','<span id="ver">wersja 614<')
open(dst,'w').write(s);print('zapisano',dst)
