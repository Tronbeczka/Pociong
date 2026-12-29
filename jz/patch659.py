# Wersja 659: „Co nowego” – wpisy 652–658
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [658,'Wyszukiwarka: po wpisaniu „apteka”, „stacja”, „ładowarka”, „parking” albo „MOP” – na górze skrót do listy „W pobliżu” albo „Po drodze”'],\n"
    " [657,'Planer z godziną wyjazdu: gdy cel zamknie się przed przyjazdem – podpowiedź „wyjazd do ok. 19:22, by zdążyć przed zamknięciem”'],\n"
    " [656,'„W pobliżu” z włączonym „Ukryj zamknięte”: gdy zostało mało czynnych miejsc – „Szukaj dalej” (apteki do 15 km, stacje i ładowarki do 20 km)'],\n"
    " [655,'W święto, gdy w OpenStreetMap nie ma godzin na święta: „Dziś święto – w inne piątki 08:00–20:00” w podglądzie miejsca i podobnie w planerze'],\n"
    " [654,'Listy „W pobliżu” i „Po drodze”: przełącznik „Ukryj zamknięte” – zostają miejsca czynne i te bez podanych godzin'],\n"
    " [653,'Planer: dotknięcie napisu „Cel: otwarte do …” pokazuje godziny celu w całym tygodniu, z dniem i godziną przyjazdu'],\n"
    " [652,'Podgląd miejsca: dotknięcie napisu z godzinami otwarcia pokazuje godziny na cały tydzień, także w święta'],\n")
rep('<span id="ver">wersja 658<','<span id="ver">wersja 659<')
open(dst,'w').write(s);print('zapisano',dst)
