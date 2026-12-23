# Wersja 454: planer – „Lista przejazdów”: przy przejeździe „możliwy pociąg ok. 10:14”, gdy wg prognozy trasy (rozkład i opóźnienia na żywo)
# pociąg może tam być mniej więcej wtedy co auto – te same przejazdy co w zdaniu „możliwy pociąg przy N przejazdach”; prognoza i lista
# odświeżane co 30 s (wyjazd „teraz”); prognoza pomija przejazdy już minięte
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""/* ===== END Wersja 453 ===== */""","""/* ===== END Wersja 453 ===== */
/* ===== Wersja 454 ===== */
#pick #rxDet .rxr.xtr .ri{box-shadow:0 0 0 3px #fbbc04}
#pick #rxDet .rxr .rt small.tw{color:#9a5b00;font-weight:600}
body.night #pick #rxDet .rxr .rt small.tw{color:#ffb74d}
/* ===== END Wersja 454 ===== */""")
rep("""function rxLbl(b){const t=(b.querySelector('.xt')||{}).textContent||'';b.setAttribute('aria-label',(b.dataset.l1||'')+(t?', ok. '+t:'')+(b.dataset.l2||''))}   // Wersja 453: opis wiersza dla czytnika""",
"""function rxLbl(b){const t=(b.querySelector('.xt')||{}).textContent||'',w=b.querySelector('.tw');b.setAttribute('aria-label',(b.dataset.l1||'')+(t?', ok. '+t:'')+(b.dataset.l2||'')+(w?'; '+w.textContent:''))}   // Wersja 453: opis wiersza dla czytnika; 454: możliwy pociąg
function rxTrainShow(R,H){   /* Wersja 454: lista przejazdów – „możliwy pociąg ok. 10:14” przy przejeździe, przy którym wg prognozy trasy pociąg może być mniej więcej wtedy co auto */
  const box=$('rxList');if(!box||route!==R)return;
  box.querySelectorAll('.rxr').forEach(b=>{
    const xt=b.querySelector('.xt'),d=H&&b._c&&xt&&xt.textContent?H.get(b._c):null;let w=b.querySelector('.tw');
    if(d){const tx='możliwy pociąg ok. '+new Date(d.t*1000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'});
      if(!w){w=document.createElement('small');w.className='tw';b.querySelector('.rt').append(w)}
      if(w.textContent!==tx)w.textContent=tx;b.classList.add('xtr')}
    else if(w){w.remove();b.classList.remove('xtr')}
    rxLbl(b)})}""")
rep("""    b.dataset.l1=ty+', '+d+' od startu';b.dataset.l2=(tr?', '+tr:'')+' – najbliższe pociągi';rxLbl(b);""","""    b.dataset.l1=ty+', '+d+' od startu';b.dataset.l2=(tr?', '+tr:'')+' – najbliższe pociągi';b._c=c;rxLbl(b);""")
rep("""  D.append(W);box.append(D)}
async function loadRouteCrossings(R,when){""","""  D.append(W);box.append(D);rxTrainShow(R,R.fcHit)}
async function loadRouteCrossings(R,when){""")
rep("""    const fc=()=>routeForecast(R,xs,when).then(q=>{if(q&&route===R)box.textContent=t+' · '+q}).catch(()=>{});""",
"""    const fc=()=>routeForecast(R,xs,when).then(q=>{if(route!==R)return;box.textContent=q?t+' · '+q:t;if(!q)R.fcHit=null;rxTrainShow(R,R.fcHit)}).catch(()=>{});R.fcRun=fc;   // Wersja 454: także lista przejazdów; od nowa co 30 s""")
rep("""for(const x of xs){const rc=projRoute(R,x.lat,x.lon,0,R.pts.length-2);if(rc.off<35&&rc.along>30)rows.push({x,al:rc.along})}""",
"""for(const x of xs){const rc=projRoute(R,x.lat,x.lon,0,R.pts.length-2);if(rc.off<35&&rc.along>30&&(when||rc.along>=(R.along||0)))rows.push({x,al:rc.along})}   // Wersja 454: bez przejazdów już minionych""")
rep("""    dl.push({al:r.al,L});""","""    dl.push({al:r.al,L,x:r.x});""")
rep("""  const h0=hit(0);""","""  const h0=hit(0);R.fcHit=new Map(h0.map(o=>[o.r.x,o.d]));   // Wersja 454: dla listy przejazdów""")
rep("""  document.querySelectorAll('#rxList .xt[data-al]').forEach(e=>{const t=xEtaTxt(route,+e.dataset.al);if(e.textContent===t)return;e.textContent=t;const b=e.closest('.rxr');if(b)rxLbl(b)})}""",
"""  document.querySelectorAll('#rxList .xt[data-al]').forEach(e=>{const t=xEtaTxt(route,+e.dataset.al);if(e.textContent===t)return;e.textContent=t;const b=e.closest('.rxr');if(b)rxLbl(b)});
  if(typeof route.fcRun==='function')route.fcRun()}   // Wersja 454: prognoza pociągów (zdanie nad listą i „możliwy pociąg” na liście) od nowa""")
rep('<span id="ver">wersja 453<','<span id="ver">wersja 454<')
open(dst,'w').write(s);print('zapisano',dst)
