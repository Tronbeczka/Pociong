# Wersja 428: planer – lista przejazdów kolejowych na wybranej trasie („Lista przejazdów”, kolejno od startu): rodzaj zabezpieczenia
# (bez zapór i świateł – na pomarańczowo, jak na pasku trasy w karcie), liczba torów, odległość od startu; dotknięcie – tablica przejazdu z najbliższymi pociągami. Dotąd planer
# podawał tylko liczbę przejazdów
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""/* ===== END Wersja 427 ===== */""","""/* ===== END Wersja 427 ===== */
/* ===== Wersja 428 ===== */
#pick #rxDet{margin:10px 0 0;border-radius:16px;background:var(--u-surf2);box-shadow:inset 0 0 0 1px var(--u-hair)}
#pick #rxDet summary{display:flex;align-items:center;gap:10px;min-height:48px;padding:0 14px;cursor:pointer;list-style:none;font-size:.95rem;font-weight:600;color:var(--u-ink)}
#pick #rxDet summary::-webkit-details-marker{display:none}
#pick #rxDet summary::before{content:"";flex:none;width:20px;height:20px;background:var(--u-ink2);-webkit-mask:var(--ic-train) center/contain no-repeat;mask:var(--ic-train) center/contain no-repeat}
#pick #rxDet summary::after{content:"";flex:none;margin-left:auto;width:20px;height:20px;background:var(--u-ink2);-webkit-mask:var(--ic-chevd) center/contain no-repeat;mask:var(--ic-chevd) center/contain no-repeat;transition:transform .2s}
#pick #rxDet[open] summary::after{transform:rotate(180deg)}
#pick #rxDet summary small{font-weight:400;color:var(--u-ink2);font-size:.84rem}
#pick #rxDet .rxL{padding:0 6px 6px}
#pick #rxDet .rxr{display:flex;align-items:center;gap:12px;width:100%;min-height:54px;margin:0;padding:6px 8px;border-radius:12px;background:transparent;color:var(--u-ink);text-align:left;box-shadow:none;font:inherit;font-weight:400}
#pick #rxDet .rxr:active{background:var(--u-surf)}
#pick #rxDet .rxr .ri{flex:none;width:34px;height:34px;border-radius:50%;display:grid;place-items:center;background:#d32f2f;color:#fff}   /* kolory jak na pasku trasy w karcie: */
#pick #rxDet .rxr.nb .ri{background:#e8710a}   /* czerwony – przejazd, pomarańczowy – bez zapór i świateł */
#pick #rxDet .rxr .ri .ic{width:18px;height:18px;margin:0}
#pick #rxDet .rxr .rt{flex:1;min-width:0;display:flex;flex-direction:column}
#pick #rxDet .rxr .rt b{font-weight:600;font-size:.95rem}
#pick #rxDet .rxr .rt small{color:var(--u-ink2);font-size:.82rem}
#pick #rxDet .rxr .rd{flex:none;font-variant-numeric:tabular-nums;color:var(--u-ink2);font-size:.9rem;font-weight:600}
/* ===== END Wersja 428 ===== */""")
rep("""<div id="rxinfo"></div>""","""<div id="rxinfo"></div><div id="rxList"></div>""")
rep("""  const box=$('rxinfo');box.textContent='';""","""  const box=$('rxinfo');box.textContent='';try{const q=$('rxList'),d=q.querySelector('details');if(d)q.dataset.open=d.open?'1':'';q.innerHTML='';q.dataset.k=''}catch(e){}   // Wersja 428: lista poprzedniej trasy znika od razu (rozwinięcie zostaje dla następnej)""")
rep("""    box.textContent=t;
    const fc=()=>routeForecast""","""    box.textContent=t;try{rxListUpd()}catch(e){}   // Wersja 428
    const fc=()=>routeForecast""")
rep("""try{['altlist','rxinfo','evinfo','wxinfo','dlst','relev'].forEach(id=>{const e=$(id);if(e)e.innerHTML=''});""","""try{['altlist','rxinfo','rxList','evinfo','wxinfo','dlst','relev'].forEach(id=>{const e=$(id);if(e)e.innerHTML=''});$('rxList').dataset.open='';""")
rep("""async function loadRouteCrossings(R,when){""","""function rxListUpd(){   /* Wersja 428: lista przejazdów kolejowych na wybranej trasie (planer) – kolejno od startu: rodzaj zabezpieczenia, liczba torów,
     odległość od startu; dotknięcie – tablica przejazdu (najbliższe pociągi) */
  const box=$('rxList');if(!box)return;const R=route,xs=R&&R.xs,L=[];
  if(R&&Array.isArray(xs)&&R.len>0&&R.pts&&R.pts.length>1)for(const c of xs){let m=null;try{m=routeCross(c)}catch(e){}if(m&&m.off<80)L.push({c,al:m.along})}   // rzut na trasę zapamiętany (jak w „Przed nami”)
  if(!L.length){box.innerHTML='';box.dataset.k='';return}
  L.sort((a,b)=>a.al-b.al);
  const k=(R.sid||'')+'|'+L.map(x=>x.c.id).join(',');if(box.dataset.k===k&&box.firstChild)return;
  const was=box.querySelector('details'),open=!!(was&&was.open)||box.dataset.open==='1';box.dataset.k=k;box.innerHTML='';
  const D=document.createElement('details');D.id='rxDet';D.open=open;
  const S=document.createElement('summary'),s1=document.createElement('span'),s2=document.createElement('small');s1.textContent='Lista przejazdów';s2.textContent='kolejno od startu';S.append(s1,s2);D.append(S);
  const W=document.createElement('div');W.className='rxL';
  for(const {c,al} of L){
    const ty=c.nb?'Bez zapór i świateł':c.br&&c.br!=='no'?'Z zaporami':c.li==='yes'?'Ze światłami':'Rodzaj nieznany',d=fmtD(al),tr=c.tr>1?plN(c.tr,'tor','tory','torów'):'';
    const b=document.createElement('button');b.type='button';b.className='rxr'+(c.nb?' nb':'');
    b.innerHTML='<span class="ri">'+icoSvg('cross')+'</span><span class="rt"><b></b><small></small></span><span class="rd"></span>';
    b.querySelector('b').textContent=ty;b.querySelector('small').textContent=['Przejazd kolejowy',tr].filter(Boolean).join(' · ');b.querySelector('.rd').textContent=d;
    b.setAttribute('aria-label',ty+', '+d+' od startu'+(tr?', '+tr:'')+' – najbliższe pociągi');
    b.onclick=()=>{try{showBoard(c)}catch(e){}};W.append(b)}
  D.append(W);box.append(D)}
async function loadRouteCrossings(R,when){""")
rep('<span id="ver">wersja 427<','<span id="ver">wersja 428<')
open(dst,'w').write(s);print('zapisano',dst)
