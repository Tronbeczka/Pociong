# Wersja 713: ramka „Przepisy za granicą” – adresy oficjalnych stron w wierszu „Strefy w miastach:” (certificat-air.gouv.fr – naklejka Crit’Air,
# miljoezoner.dk – zgłoszenie auta w duńskich strefach) są linkami (otwierają się w nowej karcie); tekst wiersza – bez zmian
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""    if(LEZ_C[k]){const s6=lab('Strefy w miastach:',LEZ_C[k]);s6.className='lz';C.append(s6)}   // Wersja 709""",
    """    if(LEZ_C[k]){const s6=lab('Strefy w miastach:','');s6.className='lz';s6.lastChild.remove();s6.append(' ');   // Wersja 709
      for(const p of LEZ_C[k].split(/(certificat-air\\.gouv\\.fr|miljoezoner\\.dk)/)){if(!p)continue;const u=LEZ_URL[p];   // Wersja 713: oficjalne strony – linki
        if(u){const a=document.createElement('a');a.href=u;a.target='_blank';a.rel='noopener';a.textContent=p;s6.append(a)}else s6.append(p)}
      C.append(s6)}""")
rep("""const CTRY_TZ={LT:'Europe/Vilnius',RO:'Europe/Bucharest',BG:'Europe/Sofia'};""","""const LEZ_URL={'certificat-air.gouv.fr':'https://www.certificat-air.gouv.fr/','miljoezoner.dk':'https://miljoezoner.dk/en'};   // Wersja 713: adresy z LEZ_C jako linki
const CTRY_TZ={LT:'Europe/Vilnius',RO:'Europe/Bucharest',BG:'Europe/Sofia'};""")
rep("""/* ===== END Wersja 712 ===== */""","""/* ===== END Wersja 712 ===== */
/* ===== Wersja 713: linki do oficjalnych stron w ramce „Przepisy za granicą” ===== */
#pick #zginfo .zgC a{color:#1558b0;font-weight:600;text-decoration:underline;text-underline-offset:2px;overflow-wrap:anywhere}   /* jak linki w ramce e-winiety (685) */
body.night #pick #zginfo .zgC a{color:var(--u-acc)}
#pick #zginfo .zgC a:focus-visible{outline:2px solid var(--u-acc);outline-offset:2px;border-radius:4px}
/* ===== END Wersja 713 ===== */""")
rep('<span id="ver">wersja 712<','<span id="ver">wersja 713<')
open(dst,'w').write(s);print('zapisano',dst)
