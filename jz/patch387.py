# Wersja 387: własne miejsca w podpowiedziach – w planerze (start, przystanki, cel) i w wyszukiwarce, od trzeciej litery, od razu (bez czekania
# na internet) pojawiają się pasujące: Dom, Praca, ulubione i ostatnie cele (do 4, z ikoną domu, teczki, gwiazdki, zegara), a pod nimi wyniki
# wyszukiwania (bez powtórzeń tego samego miejsca). Bez internetu własne miejsca zostają (dotąd tylko „Podpowiedzi niedostępne”).
# Dopasowanie: każde wpisane słowo zaczyna jakieś słowo nazwy, bez polskich znaków („dzia” → „Działka”, „sky” → „Sky Tower”)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
def svg(body,stroke=None):
    a=" fill='none' stroke='"+stroke+"' stroke-width='2.2' stroke-linecap='round' stroke-linejoin='round'" if stroke else ""
    return "url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'"+a+"%3E"+body+"%3C/svg%3E\")"
STAR=lambda c:svg("%3Cpath d='M12 3.2l2.7 5.6 6.1.8-4.5 4.2 1.1 6-5.4-2.9-5.4 2.9 1.1-6-4.5-4.2 6.1-.8z' fill='"+c+"'/%3E")
CLOCK=lambda c:svg("%3Ccircle cx='12' cy='12' r='8.5'/%3E%3Cpath d='M12 7.5V12l3 2'/%3E",c)
HOME=lambda c:svg("%3Cpath d='M4 11.2 12 4.5l8 6.7M6.5 9.4v10.1h11V9.4'/%3E%3Cpath d='M10 19.5v-5h4v5'/%3E",c)
WORK=lambda c:svg("%3Crect x='3.5' y='7.5' width='17' height='12' rx='2.5'/%3E%3Cpath d='M9 7.5v-2h6v2M3.5 12.5h17'/%3E",c)
rep("""/* ===== END Wersja 385 ===== */""","""/* ===== END Wersja 385 ===== */
/* ===== Wersja 387 ===== */
#pick #sug div.lk-fav::before{-webkit-mask-image:"""+STAR('%23000')+""";mask-image:"""+STAR('%23000')+""";background:#f2a600}
#pick #sug div.lk-rec::before{-webkit-mask-image:"""+CLOCK('%23000')+""";mask-image:"""+CLOCK('%23000')+"""}
#pick #sug div.lk-home::before{-webkit-mask-image:"""+HOME('%23000')+""";mask-image:"""+HOME('%23000')+"""}
#pick #sug div.lk-work::before{-webkit-mask-image:"""+WORK('%23000')+""";mask-image:"""+WORK('%23000')+"""}
#srchSug>div.lk-fav::before{background:var(--u-surf2) """+STAR('%23f2a600')+""" center/18px 18px no-repeat}
#srchSug>div.lk-rec::before{background:var(--u-surf2) """+CLOCK('%238a94a6')+""" center/18px 18px no-repeat}
#srchSug>div.lk-home::before{background:var(--u-surf2) """+HOME('%238a94a6')+""" center/18px 18px no-repeat}
#srchSug>div.lk-work::before{background:var(--u-surf2) """+WORK('%238a94a6')+""" center/18px 18px no-repeat}
/* ===== END Wersja 387 ===== */""")
rep("""    b.textContent=it.title;s.textContent=it.sub;d.appendChild(b);d.appendChild(s);""","""    b.textContent=it.title;s.textContent=it.sub;d.appendChild(b);d.appendChild(s);if(it.lk)d.className='lk-'+it.lk;   // Wersja 387: własne miejsce – inna ikona""")
rep("""  if(q.length<3){$('sug').innerHTML='';return}
  sugTimer=setTimeout(async()=>{
    const tok=++sugTok;
    try{const r=await geocode(q);if(tok===sugTok){showSug(r,k);if(/^Podpowiedzi niedostępne/.test($('rinfo').textContent))$('rinfo').textContent=''}}
    catch(e){$('rinfo').textContent='Podpowiedzi niedostępne: '+netErr(e)}
  },350);""","""  if(q.length<3){$('sug').innerHTML='';return}
  {const loc=locSug(q);if(loc.length){sugTok++;showSug(loc,k)}}   // Wersja 387: własne miejsca od razu
  sugTimer=setTimeout(async()=>{
    const tok=++sugTok;
    try{const r=sugMerge(locSug(q),await geocode(q));if(tok===sugTok){showSug(r,k);if(/^Podpowiedzi niedostępne/.test($('rinfo').textContent))$('rinfo').textContent=''}}
    catch(e){if(tok===sugTok){const loc=locSug(q);if(loc.length)showSug(loc,k)}$('rinfo').textContent='Podpowiedzi niedostępne: '+netErr(e)}
  },350);""")
rep("""  inp.addEventListener('input',()=>{
    clearTimeout(tm);const q=inp.value.trim();if(q.length<3){sg.innerHTML='';return}
    tm=setTimeout(async()=>{const t=++tok;
      try{const l=await geocode(q);if(t!==tok)return;sg.innerHTML='';
        l.forEach(it=>{const d=document.createElement('div'),b=document.createElement('b'),sm=document.createElement('small');b.textContent=it.title;sm.textContent=it.sub;d.appendChild(b);d.appendChild(sm);d.onclick=()=>{close();placePick(it)};sg.appendChild(d)});
        if(!l.length){const d=document.createElement('div');d.textContent='Brak wyników';sg.appendChild(d)}
      }catch(e){sg.innerHTML='';const d=document.createElement('div');d.textContent='Wyszukiwanie niedostępne: '+netErr(e);sg.appendChild(d)}   // Wersja 238: bez „Failed to fetch”
    },350);
  });""","""  inp.addEventListener('input',()=>{
    clearTimeout(tm);const q=inp.value.trim();if(q.length<3){sg.innerHTML='';return}
    const row=it=>{const d=document.createElement('div'),b=document.createElement('b'),sm=document.createElement('small');b.textContent=it.title;sm.textContent=it.sub;d.appendChild(b);d.appendChild(sm);if(it.lk)d.className='lk-'+it.lk;d.onclick=()=>{close();placePick(it)};sg.appendChild(d)};
    {const loc=locSug(q);if(loc.length){tok++;sg.innerHTML='';loc.forEach(row)}}   // Wersja 387: od razu własne miejsca (dom, praca, ulubione, ostatnie cele)
    tm=setTimeout(async()=>{const t=++tok;
      try{const l=sugMerge(locSug(q),await geocode(q));if(t!==tok)return;sg.innerHTML='';
        l.forEach(row);
        if(!l.length){const d=document.createElement('div');d.textContent='Brak wyników';sg.appendChild(d)}
      }catch(e){if(t!==tok)return;sg.innerHTML='';locSug(q).forEach(row);const d=document.createElement('div');d.textContent='Wyszukiwanie niedostępne: '+netErr(e);sg.appendChild(d)}   // Wersja 238: bez „Failed to fetch”; 387: własne miejsca zostają
    },350);
  });""")
rep("""// ---- Wersja 386: nazwa z ulubionych w poleceniu głosowym""","""// ---- Wersja 387: własne miejsca w podpowiedziach (planer, wyszukiwarka): dom, praca, ulubione, ostatnie cele – każde wpisane słowo zaczyna słowo nazwy ----
function locSug(q){
  const fold=x=>String(x||'').toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').replace(/ł/g,'l');
  const qw=fold(q).split(/[^a-z0-9]+/).filter(Boolean);if(!qw.length)return [];
  const hit=x=>{const hw=fold(x).split(/[^a-z0-9]+/).filter(Boolean);return qw.every(w=>hw.some(h=>h.startsWith(w)))};
  const out=[],same=(a,b)=>Math.abs(a.lat-b.lat)<.0007&&Math.abs(a.lon-b.lon)<.0011,add=it=>{if(isFinite(it.lat)&&isFinite(it.lon)&&!out.some(o=>same(o,it)))out.push(it)};
  const P=typeof places!=='undefined'&&places?places:{};
  if(P.home&&hit('Dom '+P.home.label))add({title:'Dom',sub:P.home.label,label:P.home.label,lat:P.home.lat,lon:P.home.lon,lk:'home'});
  if(P.work&&hit('Praca '+P.work.label))add({title:'Praca',sub:P.work.label,label:P.work.label,lat:P.work.lat,lon:P.work.lon,lk:'work'});
  (typeof favs!=='undefined'?favs:[]).forEach(f=>{if(f&&f.title&&hit(f.title+' '+(f.label||'')))add({title:f.title,sub:'Ulubione',label:f.label||f.title,lat:f.lat,lon:f.lon,lk:'fav'})});
  (P.recent||[]).forEach(r=>{if(r&&r.label&&hit(r.label)){const i=r.label.indexOf(',');add({title:(i>0?r.label.slice(0,i):r.label).trim()||r.label,sub:'Ostatni cel'+(i>0?' · '+r.label.slice(i+1).trim():''),label:r.label,lat:r.lat,lon:r.lon,lk:'rec'})}});
  return out.slice(0,4);
}
function sugMerge(loc,l){const same=(a,b)=>Math.abs(a.lat-b.lat)<.0007&&Math.abs(a.lon-b.lon)<.0011;return loc.concat((l||[]).filter(x=>!loc.some(y=>same(x,y))))}
// ---- Wersja 386: nazwa z ulubionych w poleceniu głosowym""")
rep('<span id="ver">wersja 386<','<span id="ver">wersja 387<')
open(dst,'w').write(s);print('zapisano',dst)
