# Wersja 316: polecenia głosowe – „Teraz 2 stopnie” (dotąd „2 stopni”; także „1 stopień”, „22 stopnie”, „minus 3 stopnie”);
# „kiedy pociąg”, gdy rozkładu jazdy nie ma: „Rozkład jazdy jest niedostępny – …” (dotąd zawsze „Rozkład jazdy jeszcze się wczytuje”, także po nieudanym pobraniu);
# zaparkowane auto także na „gdzie jest zaparkowany samochód”, „zaparkowane auto”, „moje auto”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""reply(wxNow?'Teraz '+wxNow.t+' stopni, '""","""reply(wxNow?'Teraz '+wxNow.t+' '+plF(wxNow.t,'stopień','stopnie','stopni')+', '""")
rep("""      if(L===null){reply('Rozkład jazdy jeszcze się wczytuje');return}""",
    """      if(L===null){reply(ttBusy?'Rozkład jazdy jeszcze się wczytuje.':'Rozkład jazdy jest niedostępny – nie wiem, kiedy przejedzie pociąg. Na przejeździe patrz na sygnalizację i rogatki.');return}   // Wersja 316""")
# zaparkowane auto także: „gdzie jest zaparkowany samochód”, „zaparkowane auto”, „moje auto” (dotąd wyśrodkowanie mapy albo „Nie rozumiem”)
rep("""|gdzie\\s+zaparkował|gdzie\\s+zaparkowal|znajdź\\s+(?:moje\\s+|mój\\s+)?(?:auto|samochód)|znajdz\\s+(?:moje\\s+|moj\\s+)?(?:auto|samochod)/.test(t)){""",
    """|gdzie\\s+zaparkował|gdzie\\s+zaparkowal|znajdź\\s+(?:moje\\s+|mój\\s+)?(?:auto|samochód)|znajdz\\s+(?:moje\\s+|moj\\s+)?(?:auto|samochod)|zaparkowan\\S*\\s+(?:auto|samochód|samochod)\\b|^(?:moje|mój|moj)\\s+(?:auto|samochód|samochod)$/.test(t)){""")
rep('<span id="ver">wersja 315<','<span id="ver">wersja 316<')
open(dst,'w').write(s);print('zapisano',dst)
