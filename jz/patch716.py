# Wersja 716: ramka „Przepisy za granicą” – wiersz „Opłaty drogowe:” (TOLL_C) przy krajach, w których opłaty nalicza się automatycznie z kamer, a auto
# z zagraniczną rejestracją dostaje rachunek pocztą: Norwegia (drogi płatne AutoPASS i promy – warto wcześniej zarejestrować auto na epass24.com:
# bez opłaty za ustalenie właściciela – autopass.no) i Szwecja (opłata kongestyjna w Sztokholmie i Göteborgu, mosty w Motali, Sundsvall i Skurubron –
# rachunek przysyła EPASS24 – transportstyrelsen.se); epass24.com jako link
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""const LEZ_URL={'certificat-air.gouv.fr':'https://www.certificat-air.gouv.fr/','miljoezoner.dk':'https://miljoezoner.dk/en'};""",
    """const LEZ_URL={'certificat-air.gouv.fr':'https://www.certificat-air.gouv.fr/','miljoezoner.dk':'https://miljoezoner.dk/en','epass24.com':'https://www.epass24.com/'};   // 716: EPASS24
const TOLL_C={   // Wersja 716: opłaty naliczane automatycznie z kamer – rachunek dla auta z zagraniczną rejestracją (ramka „Przepisy za granicą”)
  NO:'na drogach płatnych i części promów opłata naliczana automatycznie z kamer (AutoPASS); auto z zagraniczną rejestracją warto przed wyjazdem zarejestrować na epass24.com – bez dodatkowej opłaty za ustalenie właściciela.',
  SE:'w Sztokholmie i Göteborgu opłata kongestyjna, a w Motali, Sundsvall i na moście Skurubron – za przejazd mostem; naliczane automatycznie z kamer – rachunek dla auta z zagraniczną rejestracją przysyła EPASS24 (epass24.com).'};""")
rep("""      C.append(s6)}""","""      C.append(s6)}
    if(TOLL_C[k]){const s7=lab('Opłaty drogowe:','');s7.className='tl';s7.lastChild.remove();s7.append(' ');   // Wersja 716
      for(const p of TOLL_C[k].split(/(epass24\\.com)/)){if(!p)continue;const u=LEZ_URL[p];
        if(u){const a=document.createElement('a');a.href=u;a.target='_blank';a.rel='noopener';a.textContent=p;s7.append(a)}else s7.append(p)}
      C.append(s7)}""")
rep('<span id="ver">wersja 715<','<span id="ver">wersja 716<')
open(dst,'w').write(s);print('zapisano',dst)
