# Wersja 298: wstęp („Zanim ruszysz”, też „O dokładności danych”) – zgodnie z obecnym wyglądem: przy starych danych albo ich braku u góry ekranu
# pojawia się żółta informacja z ostrzeżeniem (np. „brak danych o pociągach”), a nie czerwony pasek (tak było przed zmianą wyglądu)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""<li data-ic="warn"><div><b>Gdy dane są stare lub ich brak</b>, na górze ekranu pojawi się czerwony pasek z ostrzeżeniem.</div></li>""",
    """<li data-ic="warn"><div><b>Gdy dane są stare lub ich brak</b>, u góry ekranu pojawi się żółta informacja z ostrzeżeniem (np. „brak danych o pociągach”).</div></li>""")
rep('<span id="ver">wersja 297<','<span id="ver">wersja 298<')
open(dst,'w').write(s);print('zapisano',dst)
