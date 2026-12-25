# Wersja 559: planer – rzędy przewijane w bok (skróty celów: Dom, Praca, ostatnie; wygląd auta) miękko wygaszają się przy brzegu,
# za którym jest coś jeszcze (dotąd ostatni kafelek był ucięty ostrą krawędzią panelu – wyglądało to jak błąd, a nie jak przewijanie);
# po przewinięciu do końca wygaszenie znika z tej strony
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("$('pickx').onclick=()=>{$('pick').style.display='none';",
    """// ---- Wersja 559: rzędy przewijane w bok – wygaszenie przy brzegu, za którym jest więcej (klasy hsL / hsR) ----
(function(){const hs=el=>{if(!el)return;const f=()=>{const m=el.scrollWidth-el.clientWidth;el.classList.toggle('hsR',m>4&&el.scrollLeft<m-4);el.classList.toggle('hsL',m>4&&el.scrollLeft>4)};
  el.addEventListener('scroll',f,{passive:true});try{new ResizeObserver(f).observe(el)}catch(e){addEventListener('resize',f)}
  try{new MutationObserver(f).observe(el,{childList:true,subtree:true})}catch(e){}f()};
  hs($('chips'));hs($('pickcars'))})();
$('pickx').onclick=()=>{$('pick').style.display='none';""")
rep("/* ===== END Wersja 558 ===== */",
"""/* ===== END Wersja 558 ===== */
/* ===== Wersja 559 ===== */
:is(body,body.night) #pick #chips.hsR,:is(body,body.night) #pickcars.hsR{-webkit-mask-image:linear-gradient(90deg,#000 calc(100% - 40px),transparent);mask-image:linear-gradient(90deg,#000 calc(100% - 40px),transparent)}
:is(body,body.night) #pick #chips.hsL,:is(body,body.night) #pickcars.hsL{-webkit-mask-image:linear-gradient(90deg,transparent,#000 40px);mask-image:linear-gradient(90deg,transparent,#000 40px)}
:is(body,body.night) #pick #chips.hsL.hsR,:is(body,body.night) #pickcars.hsL.hsR{-webkit-mask-image:linear-gradient(90deg,transparent,#000 40px,#000 calc(100% - 40px),transparent);mask-image:linear-gradient(90deg,transparent,#000 40px,#000 calc(100% - 40px),transparent)}
/* ===== END Wersja 559 ===== */""")
rep('<span id="ver">wersja 558<','<span id="ver">wersja 559<')
open(dst,'w').write(s);print('zapisano',dst,len(s))
