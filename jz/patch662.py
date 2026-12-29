# Wersja 662: planer – przystanki po drodze z godzinami otwarcia: „Przystanek Apteka X: zamknięte, gdy dojedziemy – otwarcie jutro o 08:00”
# (stan w chwili dojazdu do przystanku); dotknięcie – godziny w całym tygodniu z dniem i godziną dojazdu
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep('<div id="ohinfo"></div>','<div id="ohinfo"></div><div id="ohvia"></div>')
rep("/* ===== END Wersja 660 ===== */\n",
    "/* ===== END Wersja 660 ===== */\n"
    "/* ===== Wersja 662: planer – godziny otwarcia przystanków ===== */\n"
    "#pick #ohvia:empty{display:none}\n"
    "#pick #ohvia>div{display:flex;align-items:flex-start;gap:7px;margin:8px 2px 0;font-size:.88rem;line-height:1.38;font-weight:600;cursor:pointer;border-radius:8px;-webkit-tap-highlight-color:transparent}\n"
    "#pick #ohvia>div:active{opacity:.75}\n"
    "#pick #ohvia .ic{flex:none;width:16px;height:16px;margin-top:2px}\n"
    "#pick #ohvia .ic.ch{width:15px;height:15px;margin:2px 0 0 auto;opacity:.7}\n"
    "#pick #ohvia>div.on{color:#14803c}\n"
    "#pick #ohvia>div.off{color:#b3261e}\n"
    "#pick #ohvia>div.unk{color:var(--u-ink2)}\n"
    "body.night #pick #ohvia>div.on{color:#6fe3a0}\n"
    "body.night #pick #ohvia>div.off{color:#ff8f80}\n"
    "/* ===== END Wersja 662 ===== */\n")
rep("  try{ohDest(sel)}catch(e){}   // Wersja 628: godziny otwarcia celu w chwili przyjazdu\n",
    "  try{ohDest(sel)}catch(e){}   // Wersja 628: godziny otwarcia celu w chwili przyjazdu\n"
    "  try{ohVia(sel)}catch(e){}   // Wersja 662: godziny otwarcia przystanków\n")
rep("// ---- Wersja 631: ładowarka – złącza i największa moc z tagów OSM",
r"""// ---- Wersja 662: planer – przystanki z godzinami otwarcia (stan w chwili dojazdu do każdego; dotknięcie – cały tydzień) ----
function ohVia(r){
  const box=$('ohvia');if(!box)return;box.textContent='';
  const R=route;if(!r||!R||planRoute.r!==r||!R.pts||R.pts.length<2)return;
  const L=viaList.filter(v=>v&&(v.oh||osmOk(v.osm)));if(!L.length)return;
  const dep=planRoute.dt instanceof Date?planRoute.dt.getTime():nowT()*1000;
  L.forEach(v=>ohFetch(v).then(s=>{
    if(!s||planRoute.r!==r||route!==R||!viaList.includes(v)||$('pick').style.display==='none')return;
    const m=projRoute(R,v.lat,v.lon,0,R.pts.length-2),ea=dep+Math.max(0,routeT(R,m.along))*1000,Ln=ohLine(s,ea,1);if(!Ln)return;
    const nm=String(v.label||'').split(',')[0].trim(),i=viaList.indexOf(v),d=document.createElement('div');
    d.className=Ln.c;d.dataset.i=i;d.innerHTML=icoSvg('clock');
    const x=document.createElement('span');x.textContent='Przystanek'+(nm?' '+nm:'')+': '+Ln.t;d.append(x);d.insertAdjacentHTML('beforeend',icoSvg('chev','ch'));
    d.setAttribute('role','button');d.tabIndex=0;d.setAttribute('aria-haspopup','dialog');d.title='Godziny otwarcia przystanku w całym tygodniu';
    d.onclick=()=>{try{ohWeekDlg(s,{title:nm||'Przystanek'},ea)}catch(e){}};
    d.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();d.click()}};
    if(box.querySelector('[data-i="'+i+'"]'))return;   // ten sam przystanek już jest (np. drugie wywołanie)
    const nx=[...box.children].find(c=>+c.dataset.i>i);box.insertBefore(d,nx||null);   // kolejność jak na trasie
  }).catch(()=>{}));
}
// ---- Wersja 631: ładowarka – złącza i największa moc z tagów OSM""")
rep('<span id="ver">wersja 661<','<span id="ver">wersja 662<')
open(dst,'w').write(s);print('zapisano',dst)
