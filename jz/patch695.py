# Wersja 695: „Co nowego” – wpisy 689–694
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n",
    "const NEWS=[   // [wersja, nowość] – na liście najnowsze pierwsze, najwyżej 7\n"
    " [694,'Za granicą znak ograniczenia prędkości z limitami danego kraju (np. autostrada w Czechach 130, w Niemczech bez limitu), gdy mapa nie podaje własnego'],\n"
    " [693,'Lista „Przed nami”: granice państw na trasie – np. „Wjazd do Czech”'],\n"
    " [692,'Winiety także w Austrii, Słowenii i Szwajcarii – informacja w planerze z oficjalnym sklepem, znaczek na karcie trasy i przypomnienie w czasie jazdy'],\n"
    " [690,'Przypomnienie o e-winiecie można wyłączyć (Ustawienia → Jazda i bateria), np. przy rocznej e-winiecie'],\n"
    " [689,'Lista „Przed nami”: gdy cel zamyka się niedługo po przyjeździe – „otwarte do 20:00” na pomarańczowo'],\n")
rep('<span id="ver">wersja 694<','<span id="ver">wersja 695<')
open(dst,'w').write(s);print('zapisano',dst)
