# Wersja 390: szerokie ekrany (tablet, telefon w poziomie). Ustawienia: „Osiągnięcia i nowe samochody” tej samej szerokości co lista działów
# i wyszukiwanie (dotąd na tablecie rozciągnięte na cały ekran). Wyszukiwarka miejsc od 700 px szerokości jako panel z lewej (do 640 px, jak
# baner) – mapa obok zostaje widoczna, a krzyżyki nie odjeżdżają na drugi koniec ekranu. Na tablecie (od 900 px, wyższym niż telefon w poziomie)
# panel „Zgłoś zdarzenie” i tablica odjazdów przejazdu wyśrodkowane, do 680 px
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""/* ===== END Wersja 387 ===== */""","""/* ===== END Wersja 387 ===== */
/* ===== Wersja 390 ===== */
#achOpen{max-width:620px;margin-left:auto;margin-right:auto}
@media (min-width:700px){#srchBox{right:auto;width:min(640px,100%);border-radius:0 0 28px 0}}
@media (min-width:900px) and (min-height:541px){#repSheet,#xBoard{max-width:680px;margin-left:auto;margin-right:auto}}
/* ===== END Wersja 390 ===== */""")
rep('<span id="ver">wersja 389<','<span id="ver">wersja 390<')
open(dst,'w').write(s);print('zapisano',dst)
