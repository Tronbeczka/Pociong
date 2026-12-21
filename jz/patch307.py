# Wersja 307: komunikaty o rozkładzie jazdy bez wskazówek, których zwykły użytkownik nie może wykonać (wczytanie pliku zip i ręczne ładowanie
# rozkładu są tylko w ustawieniach właściciela): „Ponawiam próby – sprawdź połączenie z internetem.” zamiast „plik zip możesz też wskazać w ustawieniach”,
# na tablicy przejazdu „wczytuje się sam, gdy telefon ma internet” zamiast „wczytaj go w ustawieniach”; przy błędzie innym niż brak sieci –
# podpowiedź „Spróbuj ponownie” w wyjaśnieniu ostrzeżenia u góry. Właściciel widzi dotychczasowe wskazówki.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""         :net?'niedostępny – brak połączenia z serwerem rozkładu. Bez rozkładu aplikacja nie ostrzeże o pociągach. Ponawiam próby, plik zip możesz też wskazać w ustawieniach.':'niedostępny ('+m+'). Plik zip możesz wskazać w ustawieniach.');""",
    """         :net?'niedostępny – brak połączenia z serwerem rozkładu. Bez rozkładu aplikacja nie ostrzeże o pociągach. Ponawiam próby'+(OWNER?', plik zip możesz też wskazać w ustawieniach.':' – sprawdź połączenie z internetem.')
            :'niedostępny ('+m+').'+(OWNER?' Plik zip możesz wskazać w ustawieniach.':' Dotknij żółtego ostrzeżenia u góry ekranu i wybierz „Spróbuj ponownie”.'));   // Wersja 307: plik i ręczne ładowanie – tylko u właściciela""")
rep("""  if(L===null)h+='<div class="xs">Rozkład jazdy nie jest jeszcze wczytany – poczekaj chwilę lub wczytaj go w ustawieniach.</div>';""",
    """  if(L===null)h+='<div class="xs">Rozkład jazdy nie jest jeszcze wczytany – '+(OWNER?'poczekaj chwilę lub wczytaj go w ustawieniach.':'wczytuje się sam, gdy telefon ma internet. Poczekaj chwilę.')+'</div>';   // Wersja 307""")
rep('<span id="ver">wersja 306<','<span id="ver">wersja 307<')
open(dst,'w').write(s);print('zapisano',dst)
