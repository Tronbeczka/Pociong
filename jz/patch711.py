# Wersja 711: „Co nowego” – wpisy 707–710
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [710,'Korek na autostradzie albo drodze ekspresowej: przypomnienie o korytarzu życia – lewy pas do lewej krawędzi, pozostałe do prawej (można wyłączyć: Ustawienia → Jazda i bateria)'],\n"
    " [709,'„Przepisy za granicą” w planerze: strefy w miastach – zielona naklejka w Niemczech, Crit’Air we Francji, rejestracja auta w strefach LEZ w Belgii, strefy ZTL we Włoszech, strefy dla aut z silnikiem Diesla w Holandii i Danii'],\n"
    " [708,'Więcej krajów: Holandia, Belgia, Luksemburg, Dania i Francja – kraje na trasie, granice, limity prędkości, alkohol, opony zimowe; we Francji aplikacja nie ostrzega przed fotoradarami (jest to tam zakazane)'],\n"
    " [707,'Ograniczenia prędkości zależne od pory dnia (np. w Holandii „100 w godz. 6–19”) – znak pokazuje limit, który obowiązuje teraz'],\n")
rep('<span id="ver">wersja 710<','<span id="ver">wersja 711<')
open(dst,'w').write(s);print('zapisano',dst)
