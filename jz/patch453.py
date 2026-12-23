# Wersja 453: planer – „Lista przejazdów”: przy każdym przejeździe przybliżona godzina przejazdu (od wybranej godziny wyjazdu albo od teraz),
# odświeżana co 30 s, gdy wyjazd jest „teraz”; przejazd już minięty – bez godziny
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""/* ===== END Wersja 441 ===== */""","""/* ===== END Wersja 441 ===== */
/* ===== Wersja 453 ===== */
#pick #rxDet .rxr .rd{display:flex;flex-direction:column;align-items:flex-end;line-height:1.25}
#pick #rxDet .rxr .rd b{font-weight:600}
#pick #rxDet .rxr .rd small{font-weight:500;font-size:.78rem;color:var(--u-ink2)}
/* ===== END Wersja 453 ===== */""")
rep("""function rxListUpd(){""","""function xEtaS(R,al){   /* Wersja 453: przybliżona chwila (s) przejazdu przez miejsce „al” trasy – od wybranej godziny wyjazdu albo od teraz (od auta); już minięte – null */
  const w=planRoute.dt instanceof Date?planRoute.dt.getTime()/1000:null;if(w==null&&al<(R.along||0))return null;
  return (w!=null?w:nowT())+Math.max(0,routeT(R,al)-(w!=null?0:routeT(R,R.along||0)))}
function xEtaTxt(R,al){const s=xEtaS(R,al);return s==null?'':new Date(s*1000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'})}
function rxLbl(b){const t=(b.querySelector('.xt')||{}).textContent||'';b.setAttribute('aria-label',(b.dataset.l1||'')+(t?', ok. '+t:'')+(b.dataset.l2||''))}   // Wersja 453: opis wiersza dla czytnika
function rxRefresh(){   // Wersja 453: godziny przejazdów na liście (wyjazd „teraz”) – co 30 s i po otwarciu planera
  if(!route||planRoute.dt instanceof Date)return;
  document.querySelectorAll('#rxList .xt[data-al]').forEach(e=>{const t=xEtaTxt(route,+e.dataset.al);if(e.textContent===t)return;e.textContent=t;const b=e.closest('.rxr');if(b)rxLbl(b)})}
function rxListUpd(){""")
rep("""    b.innerHTML='<span class="ri">'+icoSvg('cross')+'</span><span class="rt"><b></b><small></small></span><span class="rd"></span>';
    b.querySelector('b').textContent=ty;b.querySelector('small').textContent=['Przejazd kolejowy',tr].filter(Boolean).join(' · ');b.querySelector('.rd').textContent=d;
    b.setAttribute('aria-label',ty+', '+d+' od startu'+(tr?', '+tr:'')+' – najbliższe pociągi');""","""    b.innerHTML='<span class="ri">'+icoSvg('cross')+'</span><span class="rt"><b></b><small></small></span><span class="rd"><b></b><small class="xt"></small></span>';
    const xt=b.querySelector('.xt');   // Wersja 453: pod odległością – godzina przejazdu
    b.querySelector('b').textContent=ty;b.querySelector('small').textContent=['Przejazd kolejowy',tr].filter(Boolean).join(' · ');b.querySelector('.rd b').textContent=d;xt.textContent=xEtaTxt(R,al);xt.dataset.al=String(Math.round(al));
    b.dataset.l1=ty+', '+d+' od startu';b.dataset.l2=(tr?', '+tr:'')+' – najbliższe pociągi';rxLbl(b);""")
rep("""  document.querySelectorAll('#altlist .arr[data-dur]').forEach(e=>{const t='przyjazd '+altArr(+e.dataset.dur);if(e.textContent!==t)e.textContent=t})}catch(e){}},30000);""",
"""  document.querySelectorAll('#altlist .arr[data-dur]').forEach(e=>{const t='przyjazd '+altArr(+e.dataset.dur);if(e.textContent!==t)e.textContent=t});rxRefresh()}catch(e){}},30000);   // Wersja 453: godziny przejazdów""")
rep("""$('pick').style.display='flex';$('planfab').style.display='none'}""","""$('pick').style.display='flex';$('planfab').style.display='none';try{rxRefresh()}catch(e){}}   // Wersja 453: godziny przejazdów od razu aktualne""")
rep('<span id="ver">wersja 452<','<span id="ver">wersja 453<')
open(dst,'w').write(s);print('zapisano',dst)
