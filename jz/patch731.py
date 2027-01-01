# Wersja 731: „Co nowego” – wpisy 726–730
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [730,'Jazda z przyczepą – limity zestawu także w Szwajcarii, Francji, Danii i Holandii'],\n"
    " [729,'Z przyczepą także czas przejazdu – wolniejsza jazda na autostradach i drogach szybkiego ruchu jest wliczona w czas trasy i godzinę przyjazdu'],\n"
    " [728,'Jazda z przyczepą (Ustawienia → Samochód): znak ograniczenia prędkości z limitem dla zestawu – w Polsce 80 na autostradach, drogach ekspresowych i dwujezdniowych, 70 na innych drogach poza zabudową; limity zestawu także w Niemczech, Czechach, na Słowacji, w Austrii, na Węgrzech, w Słowenii, Chorwacji i we Włoszech'],\n"
    " [727,'Lista „Przed nami”: przy wjeździe na prom czas rejsu'],\n"
    " [726,'Kosowo – kraje na trasie, limity; ubezpieczenie graniczne (polskie OC i Zielona Karta tam nie działają) i uwaga o wjeździe z Kosowa do Serbii'],\n")
rep('<span id="ver">wersja 730<','<span id="ver">wersja 731<')
open(dst,'w').write(s);print('zapisano',dst)
