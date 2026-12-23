# Wersja 448: widok całej trasy (trasa na mapie z planera, podgląd, przegląd trasy) – przejazdy na trasie jako kropki; pełny znak z podpisem
# („Przejazd · 1,3 km, dotknij: pociągi”) tylko dla przejazdu tuż przy aucie (do 300 m), jak przed wersją 429 – dotąd najbliższy przejazd
# do 1,8 km dostawał w oddalonym widoku znak z podpisem, który nachodził na etykiety tras do wyboru; etykiety tras do wyboru omijają kropki
# przejazdów, auto i szpilkę celu (gdy jest na to miejsce na trasie), a gdy nie ma miejsca – leżą nad kropką (dotąd kropka zasłaniała napis)
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""  const xRank=new Set(list.filter(o=>o.t===0&&o.d<1800).sort((a,b)=>a.d-b.d).slice(0,xCmp?1:3).map(o=>o.c.id));   // etykiety z odległością tylko dla najbliższych""",
"""  const xRank=new Set(list.filter(o=>o.t===0&&o.d<(rxI?300:1800)).sort((a,b)=>a.d-b.d).slice(0,xCmp?1:3).map(o=>o.c.id));   // etykiety z odległością tylko dla najbliższych (448: w widoku całej trasy – tylko tuż przy aucie)""")
rep("""  mx.save();mx.font='700 14px '+FONT_UI;
  for(const i of order){
    const r=L[i],sel=r===planRoute.r,co=r.geometry&&r.geometry.coordinates,n=co?co.length:0;if(n<2)continue;""","""  mx.save();mx.font='700 14px '+FONT_UI;
  const obs=[];   /* Wersja 448: kropki przejazdów, auto i szpilka celu – etykieta trasy stara się ich nie zasłaniać */
  {const S=new Set(),add=(c,m)=>{if(!c||S.has(c.id))return;S.add(c.id);const q=proj(c.lat,c.lon);if(q)obs.push({x:q.x,y:q.y,m})};
   for(const r of L)for(const c of (Array.isArray(r.xsN)?r.xsN:[]))add(c,7);if(route&&Array.isArray(route.xs))for(const c of route.xs)add(c,7);
   try{const c=vf&&vf.car;if(c){const q=proj(c.lat,c.lon);if(q)obs.push({x:q.x,y:q.y,m:18})}}catch(e){}
   try{if(endPt){const q=proj(endPt.lat,endPt.lon);if(q)obs.push({x:q.x,y:q.y-20,m:18})}}catch(e){}}
  const clear=b=>!obs.some(q=>q.x>b.x-q.m&&q.x<b.x+b.w+q.m&&q.y>b.y-q.m&&q.y<b.y+b.h+q.m);
  for(const i of order){
    const r=L[i],sel=r===planRoute.r,co=r.geometry&&r.geometry.coordinates,n=co?co.length:0;if(n<2)continue;""")
rep("""    let at=null,fb=null;
    for(const f of ALT_FR){
      const p=co[Math.min(n-1,Math.floor(n*f))],q=proj(p[1],p[0]);if(!q)continue;
      const b={x:q.x-w/2,y:q.y-h/2,w,h};
      if(b.x>=x0&&b.x+w<=x1&&b.y>=y0&&b.y+h<=y1){if(free(b)){at=b;break}}""","""    let at=null,fb=null,nc=null;
    for(const f of ALT_FR){
      const p=co[Math.min(n-1,Math.floor(n*f))],q=proj(p[1],p[0]);if(!q)continue;
      const b={x:q.x-w/2,y:q.y-h/2,w,h};
      if(b.x>=x0&&b.x+w<=x1&&b.y>=y0&&b.y+h<=y1){if(free(b)){if(clear(b)){at=b;break}if(!nc)nc=b}}""")
rep("""    if(!at&&fb&&free(fb))at=fb;
    if(!at)continue;""","""    if(!at&&nc)at=nc;   // Wersja 448: nie ma miejsca bez kropki, auta i szpilki – jak dotąd pierwsze wolne
    if(!at&&fb&&free(fb))at=fb;
    if(!at)continue;""")
rep("""try{drawAlts();drawRouteTop()}finally{routeCutEnd(rcut)}altLabels();drawTurnArrow();""","""try{drawAlts();drawRouteTop()}finally{routeCutEnd(rcut)}drawTurnArrow();""")
rep("""  drawPlaces();
  drawXLabels();
}""","""  altLabels();   // Wersja 448: etykiety tras do wyboru nad kropkami przejazdów i szpilkami (dotąd kropka zasłaniała napis, np. „21 m●in”)
  drawPlaces();
  drawXLabels();
}""")
rep('<span id="ver">wersja 447<','<span id="ver">wersja 448<')
open(dst,'w').write(s);print('zapisano',dst)
