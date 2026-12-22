# Wersja 385: wyszukiwarka miejsc – „Ostatnie cele” pod ulubionymi (do 5 ostatnich celów tras, bez tych z ulubionych): dotknięcie – podgląd
# miejsca albo przy trasie „Nowy cel / Dodaj przystanek”, ✕ usuwa z listy (z „Cofnij”, znika też z podpowiedzi w planerze). Ulubione i ostatnie
# w tym samym wyglądzie co wyniki wyszukiwania (ikona w kółku – gwiazdka, zegar, „P” zaparkowanego auta – nazwa pogrubiona, linie między
# wierszami, długie nazwy z wielokropkiem). Podczas wyszukiwania widać tylko wyniki (ulubione i ostatnie chowają się), a okno wyszukiwarki
# przewija się, gdy jest wyższe niż ekran (dotąd w poziomie dolna część listy była poza ekranem)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
STAR="url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Cpath d='M12 3.2l2.7 5.6 6.1.8-4.5 4.2 1.1 6-5.4-2.9-5.4 2.9 1.1-6-4.5-4.2 6.1-.8z' fill='%23f2a600'/%3E%3C/svg%3E\")"
CLOCK="url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%238a94a6' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'%3E%3Ccircle cx='12' cy='12' r='8.5'/%3E%3Cpath d='M12 7.5V12l3 2'/%3E%3C/svg%3E\")"
PARK="url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'%3E%3Crect x='3.5' y='3.5' width='17' height='17' rx='4' fill='%231a73e8'/%3E%3Cpath d='M9.6 17V7.5h3.5a3 3 0 0 1 0 6H9.6' fill='none' stroke='%23fff' stroke-width='2.2' stroke-linejoin='round'/%3E%3C/svg%3E\")"
rep("""<div id="srchSug"></div><div id="srchFavs"></div></div>""","""<div id="srchSug"></div><div id="srchFavs"></div><div id="srchRec"></div></div>""")
rep("""/* ===== END Wersja 380 ===== */""","""/* ===== END Wersja 380 ===== */
/* ===== Wersja 385 ===== */
#srchBox{box-sizing:border-box;max-height:100dvh;overflow-y:auto;overscroll-behavior:contain}
#srchSug:not(:empty)~#srchFavs,#srchSug:not(:empty)~#srchRec{display:none}
#srchFavs b.h,#srchRec b.h{display:block;font-size:.8rem;font-weight:600;opacity:1;color:var(--u-ink2);margin:14px 0 2px}
#srchFavs b.h .ic,#srchRec b.h .ic{width:14px;height:14px;margin-right:6px;vertical-align:-2px}
#srchFavs>div,#srchRec>div{display:flex;align-items:center;gap:4px;border-bottom:1px solid var(--u-hair)}
#srchFavs>div:last-child,#srchRec>div:last-child{border-bottom:0}
#srchFavs>div>span,#srchRec>div>span{flex:1;min-width:0;position:relative;padding:12px 6px 12px 48px;border-radius:12px;cursor:pointer;font-weight:600;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#srchRec>div>span b,#srchRec>div>span small{display:block;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#srchRec>div>span b{font-weight:600}
#srchRec>div>span small{font-weight:400;color:var(--u-ink2);font-size:.86rem;margin-top:1px}
#srchFavs>div>span::before,#srchRec>div>span::before{content:"";position:absolute;left:6px;top:50%;width:32px;height:32px;margin-top:-16px;border-radius:50%;background:var(--u-surf2) center/18px 18px no-repeat}
#srchFavs>div>span::before{background-image:"""+STAR+"""}
#srchFavs>div>span.pkCar::before{background-image:"""+PARK+""";background-size:20px 20px}
#srchRec>div>span::before{background-image:"""+CLOCK+"""}
#srchFavs>div>span:active,#srchRec>div>span:active{background:var(--u-surf2)}
#srchFavs>div>button,#srchRec>div>button{flex:none;width:40px;height:40px;padding:0;border-radius:50%;background:transparent;color:var(--u-ink2);opacity:1;font-size:1rem;box-shadow:none}
#srchRec span:focus-visible{outline-offset:-3px}
/* ===== END Wersja 385 ===== */""")
rep("""    sp.textContent=f.title;sp.style.padding='11px 6px';x.textContent='✕';""","""    sp.textContent=f.title;x.type='button';x.textContent='✕';""")
rep("""    sp.textContent='🅿️ Zaparkowane auto · '+new Date(P.t).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'});sp.style.padding='11px 6px';""",
"""    sp.className='pkCar';sp.textContent='Zaparkowane auto · '+new Date(P.t).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'});   // Wersja 385: ikona „P” zamiast znaku 🅿️""")
rep("""['📲','down','info']];""","""['📲','down','info'],['🕘','hist','info']];""")
rep(""" ['sug','srchSug','srchFavs','srchAlong'].forEach(id=>{""",""" ['sug','srchSug','srchFavs','srchRec','srchAlong'].forEach(id=>{""")
rep("""$('srchfab').addEventListener('click',()=>renderFavs());""","""$('srchfab').addEventListener('click',()=>renderFavs());
// ---- Wersja 385: ostatnie cele w wyszukiwarce (pod ulubionymi, bez tych, które już są w ulubionych) ----
function renderRec(){
  const b=$('srchRec');if(!b)return;b.innerHTML='';
  const same=(a,c)=>!!a&&!!c&&Math.abs(a.lat-c.lat)<.0007&&Math.abs(a.lon-c.lon)<.0011;
  const L=(places.recent||[]).filter(r=>r&&r.label&&isFinite(r.lat)&&isFinite(r.lon)&&!favs.some(f=>same(f,r))).slice(0,5);
  if(!L.length)return;
  const h=document.createElement('b');h.className='h';h.innerHTML=icoSvg('hist')+'Ostatnie cele';b.appendChild(h);
  L.forEach(r=>{const d=document.createElement('div'),sp=document.createElement('span'),x=document.createElement('button'),i=r.label.indexOf(',');
    const ti=(i>0?r.label.slice(0,i):r.label).trim()||r.label,sub=i>0?r.label.slice(i+1).trim():'';
    const tb=document.createElement('b');tb.textContent=ti;sp.append(tb);if(sub){const ts=document.createElement('small');ts.textContent=sub;sp.append(ts)}
    sp.onclick=()=>{$('srchBox').style.display='none';placePick({title:ti,sub,label:r.label,lat:r.lat,lon:r.lon})};
    x.type='button';x.textContent='✕';x.setAttribute('aria-label','Usuń z ostatnich: '+ti);
    x.onclick=e=>{e.stopPropagation();const k=places.recent.indexOf(r);if(k<0)return;places.recent.splice(k,1);savePlaces();renderRec();try{renderChips()}catch(er){}
      try{evToast('🕘 Usunięto z ostatnich',ti,[['Cofnij',()=>{if(!places.recent.includes(r)){places.recent.splice(Math.min(k,places.recent.length),0,r);savePlaces()}renderRec();try{renderChips()}catch(er){}}]],7000)}catch(er){}};
    d.append(sp,x);b.appendChild(d)});
}
$('srchfab').addEventListener('click',()=>renderRec());""")
rep('<span id="ver">wersja 384<','<span id="ver">wersja 385<')
open(dst,'w').write(s);print('zapisano',dst)
