# Wersja 732: Grecja – od 1 stycznia 2026 ogólny limit w obszarze zabudowanym 30 km/h (ustawa 5209/2025, nowy kodeks drogowy; 50 zostaje na ulicach
# z co najmniej 2 pasami w jednym kierunku i według znaków) – dane z wersji 720 (50 w zabudowie) były nieaktualne: opis limitów w planerze i przed granicą,
# szary znak bez tagu maxspeed (ulice osiedlowe i lokalne – 30; główne ulice w zabudowie – bez zgadywania, bo bywają wielopasowe), „GR:urban” → 30
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""GR:'50 w zabudowie, 90 poza, 110 na drogach ekspresowych, 130 na autostradach'""",
    """GR:'30 w zabudowie (na ulicach z co najmniej 2 pasami w jednym kierunku – 50), 90 poza, 110 na drogach ekspresowych, 130 na autostradach'""")   # 732
rep("""GR:'50 w zabudowie, 90 poza, 130 na autostradach'""","""GR:'30 w zabudowie (szersze ulice 50), 90 poza, 130 na autostradach'""")
rep("""  if(cc==='MK'&&!urb&&k!=='rs')return null;""","""  if(cc==='MK'&&!urb&&k!=='rs')return null;
  if(cc==='GR'&&(urb||k==='rs'))return k==='rs'||k==='tr'?30:null;   // Wersja 732: Grecja od 1 I 2026 – w zabudowie 30 (ulice osiedlowe i lokalne); główne ulice bywają wielopasowe (50) – bez zgadywania""")
rep("""'gr:urban':50,""","""'gr:urban':30,""")   # 732: od 1 I 2026
rep('<span id="ver">wersja 731<','<span id="ver">wersja 732<')
open(dst,'w').write(s);print('zapisano',dst)
