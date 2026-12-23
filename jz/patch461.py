# Wersja 461: planer – gdy prognoza mówi „wyjazd za ok. 8 min omija je wg rozkładu” (8 min i więcej), obok przycisk „Ustaw wyjazd na 15:28”:
# ustawia godzinę wyjazdu, trasa i prognoza liczą się od nowa (lista przejazdów z godzinami od tej chwili); przy 3 i 5 min – bez przycisku
# (godzinę wyjazdu bliższą niż 5 min planer traktuje jak „teraz”)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""/* ===== END Wersja 458 ===== */""","""/* ===== END Wersja 458 ===== */
/* ===== Wersja 461 ===== */
#pick #rxinfo .fcGo{display:inline-flex;align-items:center;width:auto;margin:6px 0 0;padding:7px 14px;border-radius:999px;font-size:.85rem;font-weight:600;background:var(--u-accSoft);color:#1558b0;box-shadow:none}
body.night #pick #rxinfo .fcGo{color:#9cc6ff}
/* ===== END Wersja 461 ===== */""")
rep("""  const h0=hit(0);R.fcHit=new Map(h0.map(o=>[o.r.x,o.d]));   // Wersja 454: dla listy przejazdów""","""  const h0=hit(0);R.fcHit=new Map(h0.map(o=>[o.r.x,o.d]));R.fcShift=null;   // Wersja 454: dla listy przejazdów; 461: przesunięcie wyjazdu""")
rep("""  if(!when)for(const sh of [180,300,480,600,900,1200,1800])if(!hit(sh).length){t+=' · wyjazd za ok. '+Math.round(sh/60)+' min omija je wg rozkładu';break}""",
"""  if(!when)for(const sh of [180,300,480,600,900,1200,1800])if(!hit(sh).length){t+=' · wyjazd za ok. '+Math.round(sh/60)+' min omija je wg rozkładu';R.fcShift=sh;break}""")
rep("""box.textContent=q?t+' · '+q:t;if(!q)R.fcHit=null;rxTrainShow(R,R.fcHit);pmBanSet()}).catch(()=>{});""",
"""box.textContent=q?t+' · '+q:t;if(!q)R.fcHit=null;rxTrainShow(R,R.fcHit);pmBanSet();if(q&&!when&&R.fcShift>=480)fcGoBtn(box,R.fcShift)}).catch(()=>{});   /* przycisk od 8 min – wyjazd bliżej niż za 5 min planer i tak liczy jako „teraz” */""")
rep("""async function loadRouteCrossings(R,when){""","""function fcGoBtn(box,sh){   /* Wersja 461: „Ustaw wyjazd na 15:23” – wyjazd później omija pociągi przy przejazdach (wg rozkładu); trasa i prognoza od nowa */
  const at=new Date(Math.round((Date.now()+sh*1000)/60000)*60000),hm=at.toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'});
  const b=document.createElement('button');b.type='button';b.className='sec fcGo';b.textContent='Ustaw wyjazd na '+hm;
  b.onclick=()=>{try{const e=$('dep'),p=n=>String(n).padStart(2,'0');e.value=at.getFullYear()+'-'+p(at.getMonth()+1)+'-'+p(at.getDate())+'T'+p(at.getHours())+':'+p(at.getMinutes());
    e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))}catch(e){}};
  box.append(document.createElement('br'),b)}   // przycisk w osobnym wierszu pod zdaniem
async function loadRouteCrossings(R,when){""")
rep('<span id="ver">wersja 460<','<span id="ver">wersja 461<')
open(dst,'w').write(s);print('zapisano',dst)
