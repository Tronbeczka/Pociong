# Wersja 431: planer – „Więcej opcji” pokazuje włączone opcje bez rozwijania (np. „wyjazd jutro 08:00 · bez autostrad · mniej przejazdów”,
# wyróżnione kolorem); bez opcji – jak dotąd opis; godzina wyjazdu, która już minęła, nie jest pokazywana (planer i tak jej nie używa)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""/* ===== END Wersja 428 ===== */""","""/* ===== END Wersja 428 ===== */
/* ===== Wersja 431 ===== */
#pick #more.on summary small{color:#1558b0;font-weight:600}body.night #pick #more.on summary small{color:var(--u-acc)}   /* ciemniejszy niebieski za dnia – kontrast drobnego napisu */
/* ===== END Wersja 431 ===== */""")
rep("""$('dep').addEventListener('change',()=>{try{if(window.viaReplan)window.viaReplan()}catch(e){}});""","""function moreSum(){   /* Wersja 431: „Więcej opcji” – włączone opcje widać bez rozwijania (godzina wyjazdu, unikanie dróg); bez opcji – opis */
  const sm=document.querySelector('#more summary small');if(!sm)return;const L=[];
  {const dv=$('dep').value,d=dv?new Date(dv):null;
   if(d&&isFinite(d.getTime())&&d.getTime()>Date.now()+300000){const day=x=>x.toDateString(),tm=new Date(Date.now()+864e5);   // jak planer: wyjazd co najmniej 5 min od teraz
     L.push('wyjazd '+(day(d)===day(new Date())?'':day(d)===day(tm)?'jutro ':d.toLocaleDateString('pl-PL',{day:'numeric',month:'numeric'})+' ')+d.toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'}))}}
  if(opts.mw)L.push('bez autostrad');if(opts.toll)L.push('bez dróg płatnych');if(opts.fer)L.push('bez promów');if(opts.x===true)L.push('mniej przejazdów');
  const t=L.length?L.join(' · '):'godzina wyjazdu, unikanie dróg, paliwo';if(sm.textContent!==t)sm.textContent=t;$('more').classList.toggle('on',L.length>0)}
$('dep').addEventListener('change',()=>{try{if(window.viaReplan)window.viaReplan()}catch(e){}});""")
rep("""$('dep').addEventListener('change',()=>{try{if(window.viaReplan)window.viaReplan()}catch(e){}});""","""$('dep').addEventListener('change',()=>{try{if(window.viaReplan)window.viaReplan()}catch(e){}});
$('dep').addEventListener('input',()=>{try{moreSum()}catch(e){}});$('dep').addEventListener('change',()=>{try{moreSum()}catch(e){}});   // Wersja 431
try{moreSum()}catch(e){}""")
rep("""['avMw','avToll','avFer','avX'].forEach(id=>$(id).onchange=()=>{opts.mw=$('avMw').checked;opts.toll=$('avToll').checked;opts.fer=$('avFer').checked;opts.x=$('avX').checked;try{localStorage.setItem('opts',JSON.stringify(opts))}catch(e){}""",
"""['avMw','avToll','avFer','avX'].forEach(id=>$(id).onchange=()=>{opts.mw=$('avMw').checked;opts.toll=$('avToll').checked;opts.fer=$('avFer').checked;opts.x=$('avX').checked;try{localStorage.setItem('opts',JSON.stringify(opts))}catch(e){}try{moreSum()}catch(e){}""")
rep("""  const same=!!opts[k]===on;opts[k]=on;if(el)el.checked=on;try{localStorage.setItem('opts',JSON.stringify(opts))}catch(e){}""","""  const same=!!opts[k]===on;opts[k]=on;if(el)el.checked=on;try{localStorage.setItem('opts',JSON.stringify(opts))}catch(e){}try{moreSum()}catch(e){}   // Wersja 431""")
rep("""opts[k]=true;if(el)el.checked=true;try{localStorage.setItem('opts',JSON.stringify(opts))}catch(e){}
       t=t.slice(0,a.index);""","""opts[k]=true;if(el)el.checked=true;try{localStorage.setItem('opts',JSON.stringify(opts))}catch(e){}try{moreSum()}catch(e){}
       t=t.slice(0,a.index);""")
rep("""        if(x.o){const z=new Date(x.t.getTime()-x.t.getTimezoneOffset()*60000).toISOString().slice(0,16);$('dep').value=z}else $('dep').value='';
        planRoute()};""","""        if(x.o){const z=new Date(x.t.getTime()-x.t.getTimezoneOffset()*60000).toISOString().slice(0,16);$('dep').value=z}else $('dep').value='';
        try{moreSum()}catch(e){}planRoute()};   // Wersja 431""")
rep("""function showPlanner(){""","""function showPlanner(){try{moreSum()}catch(e){}   /* Wersja 431: godzina wyjazdu, która w międzyczasie minęła, znika z opisu */""")
rep('<span id="ver">wersja 430<','<span id="ver">wersja 431<')
open(dst,'w').write(s);print('zapisano',dst)
