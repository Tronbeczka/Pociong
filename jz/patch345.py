# Wersja 345: lista „Przed nami” na wąskim ekranie – „Przed nami” w jednym wierszu (dotąd przy 320 px „Przed / nami”), przycisk „Powtórz”
# bez słowa „wskazówkę” poniżej 420 px – telefony w pionie (pełna nazwa dla czytnika ekranu); tekst przycisku bez łamania
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  const rp=document.createElement('button');rp.type='button';rp.innerHTML=icoSvg('volume');rp.append('Powtórz wskazówkę');rp.onclick=()=>navRepeat();""",
    """  const rp=document.createElement('button');rp.type='button';rp.innerHTML=icoSvg('volume');rp.append('Powtórz');{const w=document.createElement('span');w.className='slRpX';w.textContent=' wskazówkę';rp.append(w)}rp.setAttribute('aria-label','Powtórz wskazówkę');rp.onclick=()=>navRepeat();   // Wersja 345""")
rep("""/* ===== END Wersja 344 ===== */""","""/* ===== END Wersja 344 ===== */
/* ===== Wersja 345: nagłówek „Przed nami” na wąskim ekranie ===== */
#stepList .slH b{white-space:nowrap}
#stepList .slH button{white-space:nowrap}
@media (max-width:419px){#stepList .slRpX{display:none}}
/* ===== END Wersja 345 ===== */""")
rep('<span id="ver">wersja 344<','<span id="ver">wersja 345<')
open(dst,'w').write(s);print('zapisano',dst)
