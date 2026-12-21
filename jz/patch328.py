# Wersja 328: tablica przejazdu bez rozkładu jazdy – gdy rozkładu nie udało się pobrać: „Rozkład jazdy jest niedostępny – aplikacja ponawia próby,
# gdy telefon ma internet. Na przejeździe patrz na sygnalizację i rogatki.” (dotąd zawsze „nie jest jeszcze wczytany … Poczekaj chwilę.”);
# w trakcie pobierania – „Rozkład jazdy jeszcze się wczytuje – poczekaj chwilę.”; właściciel – z podpowiedzią o ustawieniach
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  if(L===null)h+='<div class="xs">Rozkład jazdy nie jest jeszcze wczytany – '+(OWNER?'poczekaj chwilę lub wczytaj go w ustawieniach.':'wczytuje się sam, gdy telefon ma internet. Poczekaj chwilę.')+'</div>';   // Wersja 307""",
    """  if(L===null)h+='<div class="xs">'+(ttBusy?'Rozkład jazdy jeszcze się wczytuje – poczekaj chwilę.':'Rozkład jazdy jest niedostępny – '+(OWNER?'wczytaj go w ustawieniach albo poczekaj na kolejną próbę pobrania.':'aplikacja ponawia próby, gdy telefon ma internet. Na przejeździe patrz na sygnalizację i rogatki.'))+'</div>';   // Wersja 307, 328: wczytywanie albo brak rozkładu""")
rep('<span id="ver">wersja 327<','<span id="ver">wersja 328<')
open(dst,'w').write(s);print('zapisano',dst)
