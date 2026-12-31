# Wersja 698: planer – przy trasie za granicę ramka „Przepisy za granicą: Czechy, Austria” (kraje po kolei, bez Polski); w środku dla każdego kraju limity
# prędkości (jak przed granicą, 696) i – od listopada do połowy kwietnia – zasady jazdy na oponach zimowych (Czechy 1 XI–31 III przy śniegu, lodzie lub
# szronie i na drogach ze znakiem „Zimní výbava”; Austria 1 XI–15 IV przy warunkach zimowych; Niemcy – przy gołoledzi, śniegu… opony 3PMSF; Słowacja – przy
# warstwie śniegu, lodzie lub szronie; Słowenia 15 XI–15 III – zimowe albo letnie z łańcuchami; Litwa 10 XI–31 III); ramka rozwinięta, gdy są zasady
# zimowe, inaczej zwinięta (dotknięcie rozwija); data – godzina wyjazdu z planera albo teraz; kraje bez daty w przepisach (Niemcy, Słowacja) – od 1 XI do 15 IV.
# Przy okazji: usunięcie trasy czyści też notatki o e-winiecie, czynnej aptece/stacji i przystankach (zostawały ze starej trasy)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""/* ===== END Wersja 685 ===== */""","""/* ===== END Wersja 685 ===== */
/* ===== Wersja 698: przepisy za granicą – rozwijana ramka w planerze ===== */
#pick #zginfo{margin:10px 2px 0;padding:0 12px;border-radius:14px;background:var(--u-surf2);color:var(--u-ink);font-size:.88rem;line-height:1.38}
#pick #zginfo:empty{display:none}
#pick #zginfo summary{display:flex;align-items:center;justify-content:space-between;gap:10px;min-height:44px;font-weight:700;cursor:pointer;list-style:none;-webkit-tap-highlight-color:transparent}
#pick #zginfo summary::-webkit-details-marker{display:none}
#pick #zginfo summary::after{content:"";flex:none;width:7px;height:7px;margin:0 4px 4px 0;border-right:2px solid currentColor;border-bottom:2px solid currentColor;transform:rotate(45deg);transition:transform .2s}
#pick #zginfo details[open] summary::after{margin:4px 4px 0 0;transform:rotate(225deg)}
#pick #zginfo summary:focus-visible{outline:2px solid var(--u-acc);outline-offset:2px;border-radius:8px}
#pick #zginfo .zgC{padding-bottom:10px}
#pick #zginfo .zgC b,#pick #zginfo .zgC span{display:block}
#pick #zginfo .zgC span{margin-top:2px}
#pick #zginfo .zgC em{font-style:normal;font-weight:600;color:var(--u-ink)}
@media (prefers-reduced-motion:reduce){#pick #zginfo summary::after{transition:none}}
/* ===== END Wersja 698 ===== */""")
rep("""<div id="vginfo"></div>""","""<div id="vginfo"></div><div id="zginfo"></div>""")
rep("""  try{vgNote(sel)}catch(e){}   // Wersja 682: e-winieta
""","""  try{vgNote(sel)}catch(e){}   // Wersja 682: e-winieta
  try{zgNote(sel)}catch(e){}   // Wersja 698: przepisy za granicą
""")
rep("""['altlist','rxinfo','rxList','evinfo','wxinfo','dlst','relev','sctinfo','ohinfo'].forEach(id=>""","""['altlist','rxinfo','rxList','evinfo','wxinfo','dlst','relev','sctinfo','ohinfo','vginfo','zginfo','ohalt','ohvia'].forEach(id=>""")   # 698: także notatki z 675, 662, 682
rep("""function vgAhead(al){""","""const WT_C={   // Wersja 698: opony zimowe – [od, do] (miesiąc·100 + dzień: okres, w którym zasada jest w ramce), zasada kraju
  CZ:[1101,331,'od 1 listopada do 31 marca obowiązkowe, gdy na drodze leży śnieg, lód lub szron albo można się ich spodziewać, a także na drogach ze znakiem „Zimní výbava”.'],
  AT:[1101,415,'od 1 listopada do 15 kwietnia obowiązkowe przy śniegu, błocie pośniegowym lub lodzie na drodze.'],
  DE:[1101,415,'obowiązkowe przy gołoledzi, śniegu, błocie pośniegowym lub szronie – z symbolem góry z płatkiem śniegu (3PMSF); samo oznaczenie M+S nie wystarcza.'],
  SK:[1101,415,'obowiązkowe, gdy na drodze leży warstwa śniegu, lód lub szron.'],
  SI:[1115,315,'od 15 listopada do 15 marca obowiązkowe (co najmniej 3 mm bieżnika) – albo opony letnie i łańcuchy w aucie.'],
  LT:[1110,331,'od 10 listopada do 31 marca obowiązkowe, niezależnie od pogody.']};
function wtIn(k,d){   // Wersja 698: czy data mieści się w okresie zasady zimowej kraju
  const c=WT_C[k];if(!c||!(d instanceof Date)||isNaN(d.getTime()))return false;const x=(d.getMonth()+1)*100+d.getDate();
  return c[0]<=c[1]?x>=c[0]&&x<=c[1]:x>=c[0]||x<=c[1];
}
function zgNote(r,d){   // Wersja 698: ramka „Przepisy za granicą” pod kartami tras (wybrana trasa) – kraje poza Polską w kolejności jazdy
  const el=$('zginfo');if(!el)return;el.textContent='';const c=ctryList(r);if(!c)return;
  if(!(d instanceof Date))d=planRoute.dt instanceof Date?planRoute.dt:new Date();
  const L=c.L.filter(k=>k!=='PL'&&CTRY_LIM[k]);if(!L.length)return;
  const dt=document.createElement('details'),sm=document.createElement('summary');sm.textContent='Przepisy za granicą: '+L.map(k=>CTRY_NM[k]).join(', ');dt.append(sm);
  let w=false;const lab=(t,x)=>{const s=document.createElement('span'),e=document.createElement('em');e.textContent=t;s.append(e,' '+x);return s};   // „Limity prędkości:” wytłuszczone
  for(const k of L){const C=document.createElement('div');C.className='zgC';const b=document.createElement('b');b.textContent=CTRY_NM[k];C.append(b);
    const s1=lab('Limity prędkości:',CTRY_LIM[k]+'.');C.append(s1);
    if(wtIn(k,d)){w=true;const s2=lab('Opony zimowe:',WT_C[k][2]);s2.className='wt';C.append(s2)}
    dt.append(C)}
  dt.open=w;el.append(dt);   // zimą rozwinięta (zasady o oponach), poza zimą zwinięta – same limity
}
function vgAhead(al){""")
rep('<span id="ver">wersja 697<','<span id="ver">wersja 698<')
open(dst,'w').write(s);print('zapisano',dst)
