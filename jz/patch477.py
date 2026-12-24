# Wersja 477: „Więcej opcji” dla czytnika ekranu – pole „Godzina wyjazdu” i lista rodzaju napędu mają nazwy (dotąd tylko podpowiedź / bez nazwy);
# pola baku (baterii), spalania (zużycia) i stanu baku – nazwy zostają także po wpisaniu liczby (dotąd tylko znikający tekst podpowiedzi)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep('<input id="dep" type="datetime-local" title="Wyjazd o (puste = teraz)">','<input id="dep" type="datetime-local" title="Wyjazd o (puste = teraz)" aria-label="Godzina wyjazdu (puste – teraz)">')
rep('<select id="fuelType"><option value="0">','<select id="fuelType" aria-label="Rodzaj napędu"><option value="0">')
rep("""  $('fuelLvl').placeholder=ev?'Stan baterii (%)':'Stan baku (%)';$('fuelFull').textContent=ev?'Naładowano':'Zatankowano';""",
"""  $('fuelLvl').placeholder=ev?'Stan baterii (%)':'Stan baku (%)';$('fuelFull').textContent=ev?'Naładowano':'Zatankowano';
  $('fuelCap').setAttribute('aria-label',ev?'Pojemność baterii w kWh':'Pojemność baku w litrach');$('fuelCons').setAttribute('aria-label',ev?'Zużycie energii w kWh na 100 km':'Spalanie w litrach na 100 km');
  $('fuelLvl').setAttribute('aria-label',ev?'Stan baterii w procentach':'Stan baku w procentach');   // Wersja 477: nazwy dla czytnika ekranu""")
rep('<span id="ver">wersja 476<','<span id="ver">wersja 477<')
open(dst,'w').write(s);print('zapisano',dst)
