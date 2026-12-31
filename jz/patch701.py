# Wersja 701: „Co nowego” – wpisy 696–700
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [700,'W Niemczech i Szwajcarii aplikacja nie pokazuje fotoradarów i nie ostrzega przed nimi – korzystanie z takich ostrzeżeń jest tam zakazane (informacja przed granicą i w planerze)'],\n"
    " [699,'Przejazdy kolejowe za granicą: zamiast „brak pociągów” – „za granicą – bez rozkładu jazdy” (aplikacja zna tylko polski rozkład), a tuż przy granicy – „rozkład może być niepełny”; na pasku, na tablicy przejazdu i w planerze'],\n"
    " [698,'Planer: przy trasie za granicę – ramka „Przepisy za granicą” z limitami prędkości w każdym kraju, a od listopada do połowy kwietnia także z zasadami jazdy na oponach zimowych'],\n"
    " [697,'Planer: przy trasie przez granicę – kraje na trasie po kolei, np. „kraje: Polska → Czechy → Austria”'],\n"
    " [696,'Ok. 3 km przed granicą państwa – przypomnienie o limitach prędkości w kraju, do którego wjeżdżamy (np. w Czechach 130 na autostradach)'],\n")
rep('<span id="ver">wersja 700<','<span id="ver">wersja 701<')
open(dst,'w').write(s);print('zapisano',dst)
