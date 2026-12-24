# Wersja 472: (1) „Zgłoś zdarzenie” na wąskim ekranie (320 px): prawa kolumna kafelków wychodziła poza ekran – kolumny mieszczą się zawsze,
# a przy szerokości do 340 px ikona nad napisem; (2) lista obserwowanych przejazdów: „pokaż” / „usuń” w kolorze motywu – w nocy czytelne
# (dotąd niebieski #1a73e8 na ciemnym tle, kontrast 3,5:1)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""/* ===== END Wersja 461 ===== */""","""/* ===== END Wersja 461 ===== */
/* ===== Wersja 472 ===== */
@media (max-width:520px){#repGrid{grid-template-columns:repeat(2,minmax(0,1fr))}}   /* w poziomie (od 800 px) zostają trzy kolumny z wersji 373 */
@media (max-width:340px){#repGrid button{flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:6px;padding:10px 6px}}
#histbox a.wl{cursor:pointer;margin-right:14px;color:var(--u-acc);font-weight:700}
/* ===== END Wersja 472 ===== */""")
rep("""    for(const a of [go,del])a.style.cssText='cursor:pointer;margin-right:14px;color:#1a73e8;font-weight:700';""","""    for(const a of [go,del])a.className='wl';   // Wersja 472: kolor z motywu (w nocy jaśniejszy)""")
rep('<span id="ver">wersja 471<','<span id="ver">wersja 472<')
open(dst,'w').write(s);print('zapisano',dst)
