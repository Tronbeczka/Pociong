# Wersja 322: szukanie w ustawieniach – „mikrofon”, „rozpoznawanie mowy”, „asystent” → „Polecenia głosowe – przykłady”; „mowa” → ustawienia głosu
# (dotąd „Brak ustawień pasujących do „mikrofon””)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    const SYN={ciemn:'noc',kamer:'fotoradar',cisz:'wycisz',glosno:'glosnosc',jasnos:'przyciemnij',lotnic:'zdjecia lotnicze',satel:'zdjecia lotnicze'};""",
    """    const SYN={ciemn:'noc',kamer:'fotoradar',cisz:'wycisz',glosno:'glosnosc',jasnos:'przyciemnij',lotnic:'zdjecia lotnicze',satel:'zdjecia lotnicze',
      mikrof:'polecenia glosowe',rozpozn:'polecenia glosowe',asyst:'polecenia glosowe',mowa:'glos',mowy:'glos',lektor:'glos'};   // Wersja 322: „mikrofon”, „rozpoznawanie mowy”""")
rep('<span id="ver">wersja 321<','<span id="ver">wersja 322<')
open(dst,'w').write(s);print('zapisano',dst)
