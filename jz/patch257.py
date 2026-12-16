# Wersja 257: MOP-y i punkty poboru opłat na trasie (jak w Yanosiku i Mapach Google): miejsca obsługi podróżnych (highway=rest_area/services) po naszej stronie drogi
# i bramki (barrier=toll_booth) – w pasku „co dalej” z odległością, na mapie (MOP) i głosem przed bramkami („Za kilometr punkt poboru opłat”).
# Gęstsza linia trasy w zapytaniu (co 1 km zamiast co 2,5 km) – na łukach znajdują się też stacje paliw, które dotąd wypadały poza pas wokół cięciw.
# Przypomnienie o odpoczynku po dwóch godzinach jazdy wskazuje najbliższy MOP, stację albo parking (bez bramek).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep(""" map:'M3.5 6.2l5.5-2 6 2 5.5-2v13.6l-5.5 2-6-2-5.5 2zM9 4.2v13.6M15 6.2v13.6'
};""",""" map:'M3.5 6.2l5.5-2 6 2 5.5-2v13.6l-5.5 2-6-2-5.5 2zM9 4.2v13.6M15 6.2v13.6',
 mop:'M5 9.5h11V14a5 5 0 0 1-5 5h-1a5 5 0 0 1-5-5zM16 10.5h1.3a2.6 2.6 0 0 1 0 5.2h-1.8M8.5 3.5v3M12 3.5v3M4.5 21h12',
 toll:'M6 21V5.5M4 21h4M6 9.5h14v3.5H6zM10.5 9.5v3.5M15 9.5v3.5'
};""")
# zapytanie: gęstsza linia trasy; MOP-y i bramki
rep("""    for(let d=R.along;d<=Math.min(R.len,R.along+40000);d+=2500){const q=routeAt(R,d);sample.push(q[0].toFixed(5),q[1].toFixed(5))}
    const q='[out:json][timeout:25];(nwr(around:450,'+b[0]+','+b[1]+')[amenity=parking][access!~"private|customers|no"];'+(sample.length>=4?'nwr(around:140,'+sample.join(',')+')[amenity~"^(fuel|charging_station)$"];':'')+');out center tags 80;';""",
"""    for(let d=R.along;d<=Math.min(R.len,R.along+40000);d+=1000){const q=routeAt(R,d);sample.push(q[0].toFixed(5),q[1].toFixed(5))}   // Wersja 257: co 1 km (dotąd 2,5 km)
    const L=sample.join(',');
    const q='[out:json][timeout:25];(nwr(around:450,'+b[0]+','+b[1]+')[amenity=parking][access!~"private|customers|no"];'+(sample.length>=4?'nwr(around:140,'+L+')[amenity~"^(fuel|charging_station)$"];nwr(around:300,'+L+')[highway~"^(rest_area|services)$"];node(around:150,'+L+')[barrier=toll_booth];':'')+');out center tags 160;';""")
rep("""poi=(j.elements||[]).map(e=>({id:e.id,kind:e.tags&&e.tags.amenity==='fuel'?'fuel':e.tags&&e.tags.amenity==='charging_station'?'charge':'parking',lat:e.lat??(e.center&&e.center.lat),lon:e.lon??(e.center&&e.center.lon),name:(e.tags&&(e.tags.name||e.tags.brand))||'',fee:e.tags&&e.tags.fee,cap:e.tags&&e.tags.capacity})).filter(x=>x.lat!=null);""",
"""poi=(j.elements||[]).map(e=>{const t=e.tags||{};return {id:e.id,kind:t.highway==='rest_area'||t.highway==='services'?'mop':t.barrier==='toll_booth'?'toll':t.amenity==='fuel'?'fuel':t.amenity==='charging_station'?'charge':'parking',svc:t.highway==='services',lat:e.lat??(e.center&&e.center.lat),lon:e.lon??(e.center&&e.center.lon),name:(t.name||t.brand)||'',fee:t.fee,cap:t.capacity}}).filter(x=>x.lat!=null);
    poi=poi.filter(x=>x.kind!=='mop'||poiSide(R,x));   // Wersja 257: MOP tylko po naszej stronie drogi (na autostradzie ten z drugiej strony jest niedostępny)""")
rep("""async function loadPoi(R){""","""// Wersja 257: MOP przy trasie po prawej stronie kierunku jazdy (do 250 m od trasy)
function poiSide(R,x){
  if(!R||!R.pts||R.pts.length<2)return false;
  const m=projRoute(R,x.lat,x.lon,0,R.pts.length-2);if(!m||m.off>250)return false;
  const i=Math.max(0,Math.min(R.pts.length-2,m.i)),a=R.pts[i],b=R.pts[i+1],kx=111195*Math.cos(rad(a[0]));
  const ux=(b[1]-a[1])*kx,uy=(b[0]-a[0])*111195,vx=(x.lon-a[1])*kx,vy=(x.lat-a[0])*111195;
  return ux*vy-uy*vx<0||m.off<25;   // po prawej (albo tuż przy drodze)
}
// bramki i MOP-y przed autem: odległość po trasie (położenie na trasie liczone raz na trasę)
function poiAhead(kind,max){
  if(!route||!route.pts||route.pts.length<2||!poi.length)return null;
  let b=null;
  for(const o of poi){if(o.kind!==kind)continue;
    if(!o.ra||o.ra.sid!==route.sid){const m=projRoute(route,o.lat,o.lon,0,route.pts.length-2);o.ra={sid:route.sid,al:m.along,off:m.off}}
    if(o.ra.off>(kind==='mop'?250:150))continue;const d=o.ra.al-(route.along||0);if(d>30&&d<max&&(!b||d<b.d))b={o,d}}
  return b;
}
function tollCheck(p){   // Wersja 257: „Za kilometr punkt poboru opłat” – raz na bramki
  if(!route||window.preview||(p.speed||0)<8)return;
  const t=poiAhead('toll',1300);if(!t||t.d<350)return;
  const k='toll'+Math.round(t.o.ra.al/500)+'.'+route.sid;if(tollSaid.has(k))return;tollSaid.add(k);   // raz na bramki (także w korku przed nimi)
  say(k,'Za '+(t.d>=850?'kilometr':Math.round(t.d/100)*100+' metrów')+' punkt poboru opłat.',[100],'Punkt poboru opłat');
}
var tollSaid=new Set();
async function loadPoi(R){""")
rep("""  try{oppTick(p)}catch(e){}   // Wersja 253: odcinkowy pomiar prędkości""","""  try{oppTick(p)}catch(e){}   // Wersja 253: odcinkowy pomiar prędkości
  try{tollCheck(p)}catch(e){}   // Wersja 257: punkt poboru opłat""")
# pasek „co dalej”: MOP i bramki; przejazdy kolejowe zawsze się mieszczą
rep("""    (typeof aheadList!=='undefined'?aheadList:[]).slice(0,2).forEach(a=>it.push([a.d,icoSvg('train')+fm(a.d)]));""",
"""    (typeof aheadList!=='undefined'?aheadList:[]).slice(0,2).forEach(a=>it.push([a.d,icoSvg('train')+fm(a.d),'x']));""")
rep("""    const df=near(poi.filter(x=>x.kind===(fuel.ev?'charge':'fuel')),30000,200);if(df!=null)it.push([df,icoSvg(fuel.ev?'bolt':'fuel')+fm(df)]);
    it.sort((a,b)=>a[0]-b[0]);it.slice(0,4).forEach(x=>chips.push('<span>'+x[1]+'</span>'));""",
"""    const df=near(poi.filter(x=>x.kind===(fuel.ev?'charge':'fuel')),30000,200);if(df!=null)it.push([df,icoSvg(fuel.ev?'bolt':'fuel')+fm(df)]);
    {const m=poiAhead('mop',40000);if(m)it.push([m.d,icoSvg('mop')+'MOP '+fm(m.d)])}   // Wersja 257
    {const t=poiAhead('toll',30000);if(t)it.push([t.d,icoSvg('toll')+'bramki '+fm(t.d)])}   // z napisem – sam szlaban myliłby się z zaporą przejazdu kolejowego
    const xi=it.filter(x=>x[2]==='x'),oi=it.filter(x=>x[2]!=='x').sort((a,b)=>a[0]-b[0]).slice(0,4-xi.length);   // przejazdy kolejowe zawsze, reszta – najbliższe
    xi.concat(oi).sort((a,b)=>a[0]-b[0]).forEach(x=>chips.push('<span>'+x[1]+'</span>'));""")
# mapa: MOP – niebieska tabliczka „MOP”, bramki – ikona szlabanu
rep("""function poiGfx(c,u,kind){
  c.beginPath();""","""function poiGfx(c,u,kind){
  if(kind==='mop'){   // Wersja 257: niebieska tabliczka „MOP”
    c.beginPath();c.roundRect?c.roundRect(-u*1.7,-u,u*3.4,u*2,u*.4):c.rect(-u*1.7,-u,u*3.4,u*2);c.fillStyle='#1a73e8';c.fill();c.lineWidth=Math.max(1.4,u*.18);c.strokeStyle='#fff';c.stroke();
    c.fillStyle='#fff';c.font='700 '+Math.round(u*1.05)+'px '+FONT_NUM;c.textAlign='center';c.textBaseline='middle';c.fillText('MOP',0,u*.06);return}
  if(kind==='toll'){   // bramki: szlaban na bursztynowym polu
    c.beginPath();c.roundRect?c.roundRect(-u,-u,u*2,u*2,u*.4):c.rect(-u,-u,u*2,u*2);c.fillStyle='#e37400';c.fill();c.lineWidth=Math.max(1.4,u*.18);c.strokeStyle='#fff';c.stroke();
    c.strokeStyle='#fff';c.lineCap='round';c.lineWidth=Math.max(1.3,u*.22);c.beginPath();c.moveTo(-u*.5,u*.62);c.lineTo(-u*.5,-u*.55);c.moveTo(-u*.5,-u*.12);c.lineTo(u*.62,-u*.12);c.stroke();return}
  c.beginPath();""")
rep("""    if((o.kind==='fuel'||o.kind==='charge')&&d>1500)continue;
    const q=proj(o.lat,o.lon);if(!q||q.x<-20||q.x>W+20||q.y<-20||q.y>H+20)continue;
    const u=Math.max(7,Math.min(10.5,8.5*q.k)),b=u*1.1+.6;
    C.push({x:q.x,y:q.y,u,kind:o.kind,box:[q.x-b,q.y-b,q.x+b,q.y+b],""","""    if((o.kind==='fuel'||o.kind==='charge')&&d>1500)continue;
    if((o.kind==='mop'||o.kind==='toll')&&d>3000)continue;   // Wersja 257
    const q=proj(o.lat,o.lon);if(!q||q.x<-20||q.x>W+20||q.y<-20||q.y>H+20)continue;
    const u=Math.max(7,Math.min(10.5,8.5*q.k)),b=u*1.1+.6,bw=o.kind==='mop'?u*1.8+.6:b;
    C.push({x:q.x,y:q.y,u,kind:o.kind,box:[q.x-bw,q.y-b,q.x+bw,q.y+b],""")
# przypomnienie o odpoczynku: najbliższy MOP, stacja albo parking (bez bramek)
rep("""    let near=null,nd=1e9;poi.forEach(x=>{const d=dist(p.lat,p.lon,x.lat,x.lon);if(d<nd){nd=d;near=x}});
    const where=near&&nd<15000?' Najbliżej jest '+(near.kind==='fuel'?'stacja paliw':near.kind==='charge'?'ładowarka':'parking')+""",
"""    let near=null,nd=1e9;poi.forEach(x=>{if(x.kind==='toll')return;const d=dist(p.lat,p.lon,x.lat,x.lon);if(d<nd){nd=d;near=x}});
    const where=near&&nd<15000?' Najbliżej jest '+(near.kind==='mop'?'miejsce obsługi podróżnych':near.kind==='fuel'?'stacja paliw':near.kind==='charge'?'ładowarka':'parking')+""")
rep('<span id="ver">wersja 256<','<span id="ver">wersja 257<')
open(dst,'w').write(s);print('zapisano',dst)
