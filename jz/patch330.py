# Wersja 330: planer na wąskim ekranie – krótsze podpowiedzi w polach, gdy długie się nie mieszczą („Start: Twoja lokalizacja”, „Przystanek (opcjonalnie)”,
# „Cel: ulica lub adres”); dotąd na 320 px ucięte „Start: Twoja lokalizacja (GP”, „Przystanek po drodze (opcjonaln”
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""function showPlanner(){""","""// ---- Wersja 330: krótsza podpowiedź w polu planera, gdy długa się nie mieści (pomiar szerokości tekstu przy każdej zmianie rozmiaru pola) ----
(function(){
  const P={from:['Start: Twoja lokalizacja (GPS)','Start: Twoja lokalizacja'],via:['Przystanek po drodze (opcjonalnie)','Przystanek (opcjonalnie)'],to:['Cel: wpisz ulicę lub adres','Cel: ulica lub adres']};
  let cv=null;try{cv=document.createElement('canvas').getContext('2d')}catch(e){}
  const fit=e=>{const p=P[e.id];if(!p||!cv||!e.clientWidth)return;const cs=getComputedStyle(e);
    cv.font=cs.fontStyle+' '+cs.fontWeight+' '+cs.fontSize+' '+cs.fontFamily;
    const room=e.clientWidth-(parseFloat(cs.paddingLeft)||0)-(parseFloat(cs.paddingRight)||0)-2;
    const v=cv.measureText(p[0]).width<=room?p[0]:p[1];if(e.placeholder!==v)e.placeholder=v};
  window.phFit=()=>{for(const id in P){const e=$(id);if(e)fit(e)}};
  try{const ro=new ResizeObserver(es=>{for(const x of es)fit(x.target)});for(const id in P){const e=$(id);if(e)ro.observe(e)}}catch(e){}
  try{document.fonts&&document.fonts.ready.then(()=>window.phFit())}catch(e){}
})();
function showPlanner(){""")
rep('<span id="ver">wersja 329<','<span id="ver">wersja 330<')
open(dst,'w').write(s);print('zapisano',dst)
