# Wersja 253: odcinkowy pomiar prędkości – średnia prędkość na odcinku (jak w Yanosiku): od punktu początku odcinka liczona średnia z przejechanej drogi i czasu,
# tabliczka nad paskiem dolnym (średnia, ograniczenie, droga do końca), ostrzeżenie głosem, gdy średnia przekracza ograniczenie, a na końcu – wynik.
# Dane: relacje OpenStreetMap type=enforcement + enforcement=average_speed (punkty from/to). Styl: /tmp/design/v253.css.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
css=open('/tmp/design/v253.css').read()
rep("""/* ===== END Wersja 250 ===== */
</style>""","""/* ===== END Wersja 250 ===== */
"""+css+"""</style>""")
rep('<div id="curRoad"></div>','<div id="curRoad"></div>\n<div id="oppBox"></div>')
# dane: odcinki (relacje) z punktami początku i końca
rep("""    out.push({id:e.id,lat:e.lat,lon:e.lon,dir:t.direction!=null&&!isNaN(+t.direction)?+t.direction:null,ms:t.maxspeed||'',avg,role:r&&r.role||''});
  }
  return out;
}""","""    out.push({id:e.id,lat:e.lat,lon:e.lon,dir:t.direction!=null&&!isNaN(+t.direction)?+t.direction:null,ms:t.maxspeed||'',avg,role:r&&r.role||''});
  }
  // Wersja 253: odcinki pomiaru średniej prędkości – punkty początku (from) i końca (to) z relacji, ograniczenie z relacji albo z punktów
  const nc=new Map();for(const e of el)if(e.type==='node'&&e.lat!=null)nc.set(e.id,e);
  const rels=[];
  for(const e of el)if(e.type==='relation'&&e.members&&e.tags&&e.tags.enforcement==='average_speed'){
    const f=[],t=[];let ms=e.tags.maxspeed?parseMax(e.tags.maxspeed):null;
    for(const m of e.members){const n=m.type==='node'?nc.get(m.ref):null;if(!n)continue;
      if(m.role==='from')f.push({lat:n.lat,lon:n.lon});else if(m.role==='to')t.push({lat:n.lat,lon:n.lon});
      if(ms==null&&n.tags&&n.tags.maxspeed&&(m.role==='from'||m.role==='to'||m.role==='device'))ms=parseMax(n.tags.maxspeed)}
    if(f.length&&t.length)rels.push({id:e.id,ms,from:f,to:t});
  }
  out.rels=rels;
  return out;
}""")
rep("""function camRebuild(){
  const m=new Map();for(const c of camCells.values())for(const x of c.list)if(!m.has(x.id))m.set(x.id,x);
  cams=[...m.values()];
}""","""function camRebuild(){
  const m=new Map();for(const c of camCells.values())for(const x of c.list)if(!m.has(x.id))m.set(x.id,x);
  cams=[...m.values()];
  oppRels=new Map();for(const c of camCells.values())for(const r of (c.list&&c.list.rels)||[])oppRels.set(r.id,r);   // Wersja 253
}""")
# śledzenie odcinka
rep("""// ---- Ograniczenie prędkości z danych OSM (maxspeed) ----""","""// ---- Wersja 253: odcinkowy pomiar prędkości – średnia prędkość na odcinku ----
// Początek: auto przy punkcie „from” odcinka (do 45 m), a punkt końca leży przed nami (co najmniej 200 m, ±60° od kierunku jazdy). Średnia = droga z kolejnych odczytów GPS
// (bez skoków) / czas od początku. Koniec: punkt „to” (do 35 m) albo jego minięcie; porzucenie, gdy oddalamy się od końca (zjazd z odcinka) albo po godzinie.
var opp=null,oppEnd=null,oppRels=new Map();
function kmhW(n){n=Math.abs(Math.round(n));return n===1?'kilometr':(n%10>=2&&n%10<=4&&(n%100<12||n%100>14))?'kilometry':'kilometrów'}
function oppTick(p){
  const now=(last&&last.t)||Date.now();
  if(!opp){
    if(window.preview||window.browse||(p.speed||0)<5||p.heading==null||!oppRels.size)return;
    for(const r of oppRels.values()){
      if(!r.from.some(q=>dist(p.lat,p.lon,q.lat,q.lon)<45))continue;
      let to=null;for(const q of r.to){const d=dist(p.lat,p.lon,q.lat,q.lon);if(d>=200&&angDiff(bear(p.lat,p.lon,q.lat,q.lon),p.heading)<=60&&(!to||d<to.d))to={q,d}}
      if(!to)continue;
      opp={id:r.id,to:to.q,lim:r.ms||null,t0:now,odo:0,lp:{lat:p.lat,lon:p.lon,t:now},minD:to.d,dTo:to.d,avg:null,overAt:0};oppEnd=null;
      break;
    }
    if(!opp){oppVis();return}
  }
  const o=opp,dt=(now-o.lp.t)/1000,dd=dist(o.lp.lat,o.lp.lon,p.lat,p.lon);
  if(dt>0&&dt<15&&dd/dt<70)o.odo+=dd;
  if(dt>0)o.lp={lat:p.lat,lon:p.lon,t:now};
  if(!o.lim&&limV!=null&&!limImp)o.lim=limV;   // ograniczenie z danych odcinka, a bez nich – ze znaku na drodze
  const dTo=dist(p.lat,p.lon,o.to.lat,o.to.lon),el=(now-o.t0)/1000;o.minD=Math.min(o.minD,dTo);o.dTo=dTo;
  o.avg=el>=5&&o.odo>=80?o.odo/el*3.6:null;
  if(dTo<35||(o.minD<150&&dTo>o.minD+60)){oppFinish(true);return}
  if(dTo>o.minD+1500||el>3600){oppFinish(false);return}
  if(o.avg!=null&&o.lim&&o.avg>o.lim+1&&o.odo>500&&now-o.overAt>90000){o.overAt=now;say('oppOver'+o.id+'.'+Math.round(o.odo/1000),'Średnia prędkość na odcinku przekracza ograniczenie. Proszę zwolnić.',[150,80,150],'Średnia ponad limit')}
  oppDraw();
}
function oppFinish(ok){
  const o=opp;opp=null;if(!o)return;
  if(ok&&o.avg!=null){const a=Math.round(o.avg);oppEnd={avg:a,lim:o.lim,t:Date.now()};
    say('oppEnd'+o.id,'Koniec odcinkowego pomiaru prędkości. Średnia prędkość: '+a+' '+kmhW(a)+' na godzinę.',[100],'Koniec pomiaru · średnia '+a+' km/h')}
  oppDraw();
}
function oppDraw(){
  const e=$('oppBox');if(!e)return;
  const o=opp,E=!o&&oppEnd&&Date.now()-oppEnd.t<8000?oppEnd:null;
  if(!o&&!E){e.dataset.k='';oppVis();return}
  const a=o?(o.avg!=null?Math.round(o.avg):null):E.avg,lim=o?o.lim:E.lim;
  const d=o?(o.dTo>=1000?(o.dTo/1000).toFixed(1).replace('.',',')+' km':Math.max(10,Math.round(o.dTo/10)*10)+' m'):'';
  const k=[a,lim,d,!!E].join('|');
  if(e.dataset.k!==k){e.dataset.k=k;e.textContent='';
    const mk=(c,t,p)=>{const q=document.createElement(c==='u'?'small':'span');if(c!=='u')q.className=c;if(t!=null)q.textContent=t;(p||e).append(q);return q};
    mk('ob','OPP');const c=mk('oc');const aa=mk('oa','śr. '+(a==null?'–':a),c);mk('u','km/h',aa);
    mk('od',(E?'koniec odcinka':'')+(lim?(E?' · ':'')+'limit '+lim:'')+(E?'':(lim?' · ':'')+d),c);
    e.classList.toggle('hi',a!=null&&!!lim&&a>lim);e.classList.toggle('near',!E&&a!=null&&!!lim&&a<=lim&&a>=lim-3);   // wynik na końcu: czerwony tylko ponad ograniczenie
    e.setAttribute('aria-label','Odcinkowy pomiar prędkości: średnia '+(a==null?'jeszcze nieznana':a+' km/h')+(lim?', ograniczenie '+lim:'')+(o?', do końca '+d:', koniec odcinka'));}
  oppVis();
}
function oppOn(){return !!(opp||(oppEnd&&Date.now()-oppEnd.t<8000))}
function oppVis(){   // jak tabliczka bieżącej drogi (w jej miejscu); karta pociągu i planowanie mają pierwszeństwo
  const e=$('oppBox');if(!e)return;
  if(!opp&&oppEnd&&Date.now()-oppEnd.t>=8000&&e.dataset.k){e.dataset.k='';oppEnd=null}
  const tc=$('tcard'),pk=$('pick');
  const on=oppOn()&&!!e.dataset.k&&!window.preview&&!window.browse&&!(tc&&tc.style.display==='flex')&&!(pk&&pk.style.display!=='none'&&pk.offsetHeight>0);
  if(!on){if(e.style.display!=='none')e.style.display='none';return}
  if(e.style.display!=='flex')e.style.display='flex';
  slotPlace(e);
}
// ---- Ograniczenie prędkości z danych OSM (maxspeed) ----""")
rep("""function crPlace(){   // nad paskiem dolnym (i nad podpisem mapy, gdy leży nad paskiem), na środku – między prędkością i znakiem limitu a przyciskami z prawej
  const e=$('curRoad'),bar=$('bar');if(!e||!bar)return;""","""function crPlace(){slotPlace($('curRoad'))}
function slotPlace(e){   // nad paskiem dolnym (i nad podpisem mapy, gdy leży nad paskiem), na środku – między prędkością i znakiem limitu a przyciskami z prawej
  const bar=$('bar');if(!e||!bar)return;""")
rep("""  const on=!!crK&&!!last&&Date.now()-crSeen<20000&&""","""  const on=!!crK&&!!last&&Date.now()-crSeen<20000&&!oppOn()&&""")
rep("""    try{crVis()}catch(e){}   // Wersja 250""","""    try{oppVis()}catch(e){}   // Wersja 253: średnia na odcinkowym pomiarze (w miejscu tabliczki drogi)
    try{crVis()}catch(e){}   // Wersja 250""")
rep("""  try{crUpd(p)}catch(e){}   // Wersja 250""","""  try{oppTick(p)}catch(e){}   // Wersja 253: odcinkowy pomiar prędkości
  try{crUpd(p)}catch(e){}   // Wersja 250""")
rep("""  for(const id of ['lfab','rfab','speed','lim','compass','setfab','repfab','sndfab','tcard','jp','curRoad']){""",
"""  for(const id of ['lfab','rfab','speed','lim','compass','setfab','repfab','sndfab','tcard','jp','curRoad','oppBox']){""")
# zapowiedź niższego ograniczenia: mały znak i odległość
rep("""{const ln=$('limn');if(limNext&&now-limNext.t<20000){ln.textContent='dalej '+limNext.v+' (za '+limNext.d+' m)';ln.style.display='block'}else ln.style.display='none'}""",
"""{const ln=$('limn');if(limNext&&now-limNext.t<20000){const k=limNext.v+'|'+limNext.d;if(ln.dataset.k!==k){ln.dataset.k=k;ln.textContent='';const q=document.createElement('span');q.className='ls';q.textContent=limNext.v;ln.append(q,'za '+limNext.d+' m');ln.setAttribute('aria-label','Dalej ograniczenie do '+limNext.v+' km/h, za '+limNext.d+' m')}ln.style.display='block'}else ln.style.display='none'}   // Wersja 253: mały znak i odległość""")
rep("""    if(land){put(ln,'left',limL+lw/2-35);put(ln,'bottom',limT+4);put(lf,'bottom',base+sh+6)}""",
"""    if(land){put(ln,'left',limL+lw/2-(ln.offsetWidth||70)/2);put(ln,'bottom',limT+4);put(lf,'bottom',base+sh+6)}   // Wersja 253: wyśrodkowana nad znakiem (szerokość z treści)""")
rep("""    else{put(ln,'left',limL+lw+6);put(ln,'bottom',limB+(lh-19)/2);""","""    else{put(ln,'left',limL+lw+6);put(ln,'bottom',limB+(lh-(ln.offsetHeight||19))/2);""")
rep('<span id="ver">wersja 252<','<span id="ver">wersja 253<')
open(dst,'w').write(s);print('zapisano',dst)
