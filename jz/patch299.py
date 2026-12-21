# Wersja 299: „Gdzie jestem” przy przejeździe kolejowym (do 150 m): wiersz „Przejazd kolejowy · 40 m stąd · z zaporami” i przycisk
# „Awaria przejazdu lub auto na torach” – karta awarii przejazdu (112, numer z naklejki przy przejeździe, współrzędne przejazdu).
# W udostępnianym tekście – „Przy przejeździe kolejowym (40 m)”.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""   +'<div><small>Współrzędne GPS</small><b class="ll" id="whLL">'+esc(w.ll)+(w.acc?'<span class="acc">±'+Math.max(1,Math.round(w.acc))+' m</span>':'')+'</b></div></div>'""",
    """   +'<div><small>Współrzędne GPS</small><b class="ll" id="whLL">'+esc(w.ll)+(w.acc?'<span class="acc">±'+Math.max(1,Math.round(w.acc))+' m</span>':'')+'</b></div>'
   +(xc?'<div><small>Przejazd kolejowy</small><b id="whX">'+Math.max(5,Math.round(xc.d/5)*5)+' m stąd'+(xk?' · '+xk:'')+'</b></div>':'')+'</div>'   // Wersja 299""")
rep("""  const B=$('xBoard');B.dataset.c='';try{stepListClose()}catch(e){}try{$('repSheet').style.display='none'}catch(e){}
  const esc=x=>""","""  const B=$('xBoard');B.dataset.c='';try{stepListClose()}catch(e){}try{$('repSheet').style.display='none'}catch(e){}
  let xc=null;try{xc=nearestX(150)}catch(e){}   // Wersja 299: przejazd kolejowy tuż obok – utknięcie na torach, awaria rogatek
  const xk=xc?(xc.nb?'bez zapór i świateł':xc.br&&xc.br!=='no'?'z zaporami':xc.li==='yes'?'ze światłami':''):'';
  const esc=x=>""")
rep("""   +'<button type="button" id="whShr">'+icoSvg('share')+'<span>Udostępnij lokalizację</span></button>'
   +'<div class="xs xfn">Włącz światła awaryjne""","""   +(xc?'<button type="button" id="whFail">'+icoSvg('warn')+'<span>Awaria przejazdu lub auto na torach</span></button>':'')
   +'<button type="button" id="whShr">'+icoSvg('share')+'<span>Udostępnij lokalizację</span></button>'
   +'<div class="xs xfn">Włącz światła awaryjne""")
rep("""  $('xBoardX').onclick=()=>{B.style.display='none'};
  let addr='';""","""  $('xBoardX').onclick=()=>{B.style.display='none'};
  if(xc)$('whFail').onclick=()=>showFail(xc);
  let addr='';""")
rep("""+'Współrzędne: '+w.ll+'. Mapa: https://www.google.com/maps?q='+w.lat.toFixed(5)+','+w.lon.toFixed(5);""",
    """+(xc?'Przy przejeździe kolejowym ('+Math.max(5,Math.round(xc.d/5)*5)+' m). ':'')+'Współrzędne: '+w.ll+'. Mapa: https://www.google.com/maps?q='+w.lat.toFixed(5)+','+w.lon.toFixed(5);""")
rep("""/* ===== END Wersja 295 ===== */""","""/* ===== END Wersja 295 ===== */
/* ===== Wersja 299: „Gdzie jestem” przy przejeździe ===== */
#xBoard #whFail{background:transparent;color:#b3261e;box-shadow:inset 0 0 0 1.5px rgba(211,47,47,.5)}
body.night #xBoard #whFail{color:#ff8a80;box-shadow:inset 0 0 0 1.5px rgba(255,138,128,.45)}
/* ===== END Wersja 299 ===== */""")
rep('<span id="ver">wersja 298<','<span id="ver">wersja 299<')
open(dst,'w').write(s);print('zapisano',dst)
