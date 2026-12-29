# Wersja 654: „W pobliżu” i „Po drodze” – przełącznik „Ukryj zamknięte” (według godzin z OpenStreetMap; miejsca bez godzin zostają na liście)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("/* ===== END Wersja 653 ===== */\n",
    "/* ===== END Wersja 653 ===== */\n"
    "/* ===== Wersja 654: „W pobliżu” / „Po drodze” – przełącznik „Ukryj zamknięte” w nagłówku listy ===== */\n"
    "#srchAlong b.h.hsw{display:flex;align-items:center}\n"
    "#srchAlong b.h .hs{margin-left:auto;display:inline-flex;align-items:center;gap:5px;min-height:32px;padding:5px 11px 5px 9px;border-radius:999px;background:var(--u-surf2);color:var(--u-ink);\n"
    "  border:1px solid var(--u-hair);font-size:.8rem;font-weight:600;line-height:1.2;box-shadow:none;white-space:nowrap}\n"
    "#srchAlong b.h .hs .ic{width:14px;height:14px;margin:0;vertical-align:0}\n"
    "#srchAlong b.h .hs[aria-pressed=true]{background:var(--u-accSoft);border-color:var(--u-acc)}\n"
    "/* ===== END Wersja 654 ===== */\n")
# pdList – większy zapas, gdy część listy jest ukryta
rep("function pdList(kind){   // [{o, d – droga po trasie, off – odległość od trasy, goal – parking: odległość od celu}]",
    "function pdList(kind,lim){   // [{o, d – droga po trasie, off – odległość od trasy, goal – parking: odległość od celu}]; lim – ile najwyżej (domyślnie 8)")
rep("  out.sort(kind==='parking'?(a,b)=>a.goal-b.goal:(a,b)=>a.d-b.d);\n  return out.slice(0,8);\n}",
    "  out.sort(kind==='parking'?(a,b)=>a.goal-b.goal:(a,b)=>a.d-b.d);\n  return out.slice(0,lim||8);\n}")
# przełącznik – wspólny dla obu list
rep("function pdClose(){$('srchBox').style.display='none';",
r"""// ---- Wersja 654: przełącznik „Ukryj zamknięte” – ukrywa miejsca zamknięte według godzin z OpenStreetMap (bez godzin – zostają); do zamknięcia aplikacji ----
var pdHide=false;
function pdHideBtn(h,re){   // h – nagłówek listy, re – ponowne rysowanie listy
  const x=document.createElement('button');x.type='button';x.className='hs';x.setAttribute('aria-pressed',pdHide?'true':'false');
  x.innerHTML=icoSvg(pdHide?'check':'eyeoff');x.append('Ukryj zamknięte');x.title='Według godzin otwarcia z OpenStreetMap – miejsca bez godzin zostają';
  x.onclick=()=>{const k=pdHideBtn.k;pdHide=!pdHide;re();const b=$('srchAlong');if(!b)return;
    const c=k&&[...b.querySelectorAll('.ch button')].find(y=>y.dataset.k===k);if(c)c.click();   // ta sama kategoria co przed przełączeniem
    const y=b.querySelector('button.hs');if(y)try{y.focus({preventScroll:true})}catch(e){}};
  h.classList.add('hsw');h.append(x);
}
function pdClose(){$('srchBox').style.display='none';""")
# Po drodze
rep("  if(!route||window.preview||window.browse||!route.pts||route.pts.length<2)return;\n  const cats=PD_CAT.map(([k,t,ic,one])=>({k,t,ic,one,l:pdList(k)})).filter(c=>c.l.length);\n  if(!cats.length)return;\n  const h=document.createElement('b');h.className='h';h.innerHTML=icoSvg('route');h.append('Po drodze');",
    "  if(!route||window.preview||window.browse||!route.pts||route.pts.length<2)return;\n  pdHideBtn.k=null;\n"
    "  const shut=(k,it)=>{if(!it.o.oh)return false;const e=xEtaS(route,k==='parking'?route.len:it.o.ra.al);return e!=null&&ohShut(it.o.oh,e*1000)};   // Wersja 654: zamknięte, gdy dojedziemy\n"
    "  const cats=PD_CAT.map(([k,t,ic,one])=>{const A=pdList(k,40);return {k,t,ic,one,A,l:(pdHide?A.filter(it=>!shut(k,it)):A).slice(0,8),sh:A.slice(0,8).some(it=>shut(k,it))}}).filter(c=>c.A.length);\n"
    "  if(!cats.length)return;\n  const h=document.createElement('b');h.className='h';h.innerHTML=icoSvg('route');h.append('Po drodze');\n"
    "  if(pdHide||cats.some(c=>c.sh))pdHideBtn(h,pdRender);")
rep("  const show=c=>{[...ch.children].forEach(x=>x.classList.toggle('on',x.dataset.k===c.k));ls.innerHTML='';\n    for(const it of c.l){\n      const o=it.o,nm=o.name||c.one,r=document.createElement('div'),tx=document.createElement('div');tx.className='t';\n      const sub=c.k==='parking'?",
    "  const show=c=>{pdHideBtn.k=c.k;[...ch.children].forEach(x=>x.classList.toggle('on',x.dataset.k===c.k));ls.innerHTML='';\n"
    "    if(!c.l.length){const w=document.createElement('small');w.className='wait';w.textContent='Brak czynnych w chwili przyjazdu – wszystkie będą zamknięte (godziny z OpenStreetMap).';ls.append(w)}   // 654\n"
    "    for(const it of c.l){\n      const o=it.o,nm=o.name||c.one,r=document.createElement('div'),tx=document.createElement('div');tx.className='t';\n      const sub=c.k==='parking'?")
# W pobliżu
rep("  const cats=NB_CAT.map(([k,t,ic,one])=>({k,t,ic,one,l:nbC.L.filter(o=>o.kind===k).map(o=>({o,d:dist(p.lat,p.lon,o.lat,o.lon)})).sort((x,y)=>x.d-y.d).slice(0,8)})).filter(c=>c.l.length);",
    "  const nw=nowT()*1000,shut=it=>ohShut(it.o.oh,nw);   // Wersja 654: zamknięte teraz\n"
    "  const cats=NB_CAT.map(([k,t,ic,one])=>{const A=nbC.L.filter(o=>o.kind===k).map(o=>({o,d:dist(p.lat,p.lon,o.lat,o.lon)})).sort((x,y)=>x.d-y.d);\n"
    "    return {k,t,ic,one,A,l:(pdHide?A.filter(it=>!shut(it)):A).slice(0,8),sh:A.slice(0,8).some(shut)}}).filter(c=>c.A.length);")
rep("  if(!cats.length){const w=document.createElement('small');w.className='wait';w.textContent='W pobliżu nie ma stacji, ładowarek, parkingów ani aptek na mapie.';ls.append(w);return}\n  const show=c=>{[...ch.children].forEach(x=>x.classList.toggle('on',x.dataset.k===c.k));ls.innerHTML='';\n",
    "  if(!cats.length){const w=document.createElement('small');w.className='wait';w.textContent='W pobliżu nie ma stacji, ładowarek, parkingów ani aptek na mapie.';ls.append(w);return}\n"
    "  if(pdHide||cats.some(c=>c.sh))pdHideBtn(h,nbRender);   // 654\n"
    "  const show=c=>{pdHideBtn.k=c.k;[...ch.children].forEach(x=>x.classList.toggle('on',x.dataset.k===c.k));ls.innerHTML='';\n"
    "    if(!c.l.length){const w=document.createElement('small');w.className='wait';w.textContent='Brak czynnych teraz – wszystkie w pobliżu są zamknięte (godziny z OpenStreetMap).';ls.append(w)}   // 654\n")
rep("function nbRender(){\n  const b=$('srchAlong'),p=last;if(!b)return;b.innerHTML='';b.style.display='none';",
    "function nbRender(){\n  const b=$('srchAlong'),p=last;if(!b)return;b.innerHTML='';b.style.display='none';pdHideBtn.k=null;")
rep('<span id="ver">wersja 653<','<span id="ver">wersja 654<')
open(dst,'w').write(s);print('zapisano',dst)
