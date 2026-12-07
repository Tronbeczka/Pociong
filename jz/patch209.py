# Wersja 209: znaki i światła na mapie nie nakładają się po oddaleniu (jedna ikona świateł na skrzyżowanie, każda ikona tylko tam, gdzie jest miejsce),
# rysowanie z gotowych obrazków zamiast kształtów w każdej klatce
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:90]);s=s.replace(a,b)
# 1) ikona rysowana na dowolnym płótnie (z niej powstają gotowe obrazki)
rep("function drawSignIcon(kind,x,y,u){   // małe oznaczenia: u = promień w px\n  mx.save();",
    "function drawSignIcon(kind,x,y,u,c){   // małe oznaczenia: u = promień w px; c – płótno (domyślnie nakładka mapy)\n  const mx=c||mk.getContext('2d');\n  mx.save();")
# 2) nowe rysowanie znaków
NEW=r"""// ================= Wersja 209: znaki i światła na mapie bez nakładania się =================
// Dotąd każdy węzeł sygnalizacji z OSM (zwykle 2–8 na skrzyżowaniu) i każdy znak miał własną ikonę, rysowaną od nowa kształtami w każdej klatce: po oddaleniu
// mapy ikony świateł zlewały się w grudki, a przy setkach ikon rysowanie kosztowało. Teraz:
// – światła skrzyżowania (do 40 m od świateł z największą liczbą sąsiadów) to jedna grupa: gdy na ekranie są blisko siebie, rysujemy jedną ikonę na jej środku,
//   po przybliżeniu – jak dawniej każdą osobno,
// – ikona dostaje miejsce tylko wtedy, gdy nie zachodzi na już postawioną (pierwszeństwo: znaki na trasie, potem ikony widoczne w poprzedniej klatce, potem
//   reszta; wśród nich światła i STOP przed drobnymi znakami, a z równie ważnych – bliższe autu); widoczna ikona zachowuje miejsce przy mniejszym odstępie,
//   więc przy obracaniu i przesuwaniu mapy nie „miga”,
// – im mapa bardziej oddalona, tym większy odstęp między ikonami z okolicy i tym mniej rodzajów: najpierw znikają drobne znaki (ustąp, progi), potem STOP,
//   przy mocnym oddaleniu zostają tylko światła skrzyżowań – rzadziej; znaki na trasie zostają zawsze (też bez nakładania),
// – ikony to gotowe obrazki (rysowane raz dla danego rodzaju i wielkości), więc kolejna klatka to tylko ich wklejenie.
const SG_SPR=new Map(),SGP={prev:new Set(),cur:new Set(),G:new Map(),last:{r:0,a:0}};
// obrys ikony (z obwódką) w jednostkach u: lewo, góra, prawo, dół
const SG_BOX={lights:[-.66,-1,.66,1],stop:[-1.15,-1.15,1.15,1.15],give_way:[-1.22,-.98,1.22,1.13],bump:[-1.26,-1.2,1.26,1.01],works:[-1.26,-1.2,1.26,1.01],accident:[-1.26,-1.2,1.26,1.01],camera:[-1.08,-.78,1.08,.78],crossing:[-.98,-.98,.98,.98]};
function sgSprite(kind,u){
  const uq=Math.round(u*4)/4,r=Math.min(2,window.devicePixelRatio||1),key=kind+'|'+uq+'|'+r;let sp=SG_SPR.get(key);if(sp)return sp;
  if(SG_SPR.size>400)SG_SPR.clear();
  const half=Math.ceil(uq*1.45+3),cv=document.createElement('canvas');cv.width=cv.height=Math.ceil(2*half*r);
  const c=cv.getContext('2d');c.setTransform(r,0,0,r,0,0);drawSignIcon(kind,half,half,uq,c);
  sp={cv,half,r};SG_SPR.set(key,sp);return sp;
}
function sgPut(kind,x,y,u){const sp=sgSprite(kind,u),r=sp.r;mx.drawImage(sp.cv,Math.round((x-sp.half)*r)/r,Math.round((y-sp.half)*r)/r,sp.cv.width/r,sp.cv.height/r)}
const SG_TIER={accident:0,works:0,lights:0,stop:0};   // przy braku miejsca ważniejsze: światła, STOP, zdarzenia (przed ustąp, przejściami i progami)
function sgMinS(kind){return kind==='lights'?.12:kind==='stop'?.3:.45}   // od jakiego przybliżenia (px na metr) rodzaj znaku jest na mapie okolicy
function sgGap(){const s=scaleCur;return s>=.7?3:Math.min(22,3+(.7-s)*40)}   // odstęp między ikonami okolicy w px: rośnie przy oddalaniu
// czy ikona mieści się bez nakładania na postawione (odstęp G px; ikona widoczna w poprzedniej klatce – o 2,5 px mniej); jeśli tak – zajmuje miejsce
function sgFree(kind,x,y,u,key,G){
  const b=SG_BOX[kind]||SG_BOX.lights,g=SGP.prev.has(key)?Math.max(.5,G-2.5):G,x0=x+b[0]*u-.6,y0=y+b[1]*u-.6,x1=x+b[2]*u+.6,y1=y+b[3]*u+.6,CS=40,c0=Math.floor(x/CS),r0=Math.floor(y/CS),n=g>4?2:1;
  for(let i=c0-n;i<=c0+n;i++)for(let j=r0-n;j<=r0+n;j++){const a=SGP.G.get(i*8192+j);if(a)for(const p of a)if(x0-g<p[2]&&x1+g>p[0]&&y0-g<p[3]&&y1+g>p[1])return false}
  const k=c0*8192+r0;let a=SGP.G.get(k);if(!a)SGP.G.set(k,a=[]);a.push([x0,y0,x1,y1]);SGP.cur.add(key);return true;
}
function drawSignsAll(){
  SGP.prev=SGP.cur;SGP.cur=new Set();SGP.G.clear();
  const R=placeRouteSigns(),A=placeAreaSigns();
  for(const it of A)sgPut(it.k,it.x,it.y,it.u);
  for(let i=R.length-1;i>=0;i--){const it=R[i];sgPut(it.k,it.x,it.y,it.u)}   // trasa nad resztą
  SGP.last={r:R.length,a:A.length};
}
// znaki na trasie: tuż za prawym brzegiem jezdni (przy oddaleniu i pochyleniu trzymają się trasy); gdy brak miejsca, zostaje ważniejszy, a z równie ważnych – bliższy
function placeRouteSigns(){
  const out=[];if(!rSigns.length||!route)return out;
  const W=window.innerWidth,H=window.innerHeight,tr=k=>SG_TIER[k]===0?0:1;
  for(const sg of rSigns.slice().sort((a,b)=>tr(a.kind)-tr(b.kind)||a.d-b.d)){
    if(!sigShow(sg.kind))continue;
    const q=proj(sg.lat,sg.lon);if(!q)continue;
    const k=q.k,u=Math.max(8,Math.min(12.5,10.5*k));
    let hw=null;try{hw=lnHalfPx(route,route.along+sg.d)}catch(e){}   // droga z pasami jest szersza: znak stoi za jej brzegiem
    const bg=rad(sg.brg),off=((hw==null?rw('tr',scaleCur)/2:hw)+u*1.1)/scaleCur;
    const q2=proj(sg.lat-Math.sin(bg)*off/111195,sg.lon+Math.cos(bg)*off/(111195*Math.cos(rad(sg.lat))));if(!q2)continue;
    const x=q2.x,y=q2.y;
    if(x<-30||x>W+30||y<-30||y>H+30)continue;
    if(sgFree(sg.kind,x,y,u,'r'+sg.kind+sg.lat.toFixed(5)+','+sg.lon.toFixed(5),3))out.push({k:sg.kind,x,y,u});
  }
  return out;
}
// znaki i światła z całej okolicy (bez fotoradarów – osobna warstwa – i przejść dla pieszych, które są tylko na trasie); światła złączone w skrzyżowania.
// Liczone raz dla danej wersji danych; kolejność łączenia nie zależy od miejsca auta, więc grupy nie zmieniają się w czasie jazdy.
function sgItems(){
  if(signs.items&&signs.itemsV===signs.v)return signs.items;
  const all=signs.all||signs.list.concat(signs.lights||[],signs.haz||[]),items=[],L=[];
  for(const sg of all){if(sg.kind==='camera'||sg.kind==='crossing')continue;if(sg.kind==='lights')L.push(sg);else items.push({lat:sg.lat,lon:sg.lon,kind:sg.kind,id:sg.id})}
  const cl=Math.cos(rad(L.length?L[0].lat:52)),DY=.00037,DX=.00037/cl,G=new Map(),key=(a,b)=>a*2e6+b,R2=40*40;
  for(const sg of L){const k=key(Math.floor(sg.lat/DY),Math.floor(sg.lon/DX));let a=G.get(k);if(!a)G.set(k,a=[]);a.push(sg)}
  const N=new Map();
  for(const sg of L){const r=[],by=Math.floor(sg.lat/DY),bx=Math.floor(sg.lon/DX);
    for(let u=-1;u<=1;u++)for(let w=-1;w<=1;w++){const a=G.get(key(by+u,bx+w));if(a)for(const o of a){const dy=(o.lat-sg.lat)*111195,dx=(o.lon-sg.lon)*111195*cl;if(dy*dy+dx*dx<R2)r.push(o)}}
    N.set(sg,r)}
  const used=new Set();
  for(const sg of L.slice().sort((a,b)=>N.get(b).length-N.get(a).length||a.lat-b.lat||a.lon-b.lon)){   // środki skrzyżowań (najwięcej świateł wokół) najpierw
    if(used.has(sg))continue;
    const m=N.get(sg).filter(o=>!used.has(o));let la=0,lo=0;for(const o of m){used.add(o);la+=o.lat;lo+=o.lon}
    la/=m.length;lo/=m.length;let rr=0;for(const o of m)rr=Math.max(rr,Math.hypot((o.lat-la)*111195,(o.lon-lo)*111195*cl));
    items.push({m,lat:la,lon:lo,rad:rr,kind:'lights',id:'c'+sg.id});   // rad – promień grupy w metrach
  }
  signs.items=items;signs.itemsV=signs.v;return items;
}
function placeAreaSigns(){
  const out=[],car=vf&&vf.car?vf.car:last;if(!signs||!car||!(scaleCur>=.09)||sigDens==='route'||sigDens==='off')return out;
  const cam=(vf&&vf.cam)||car,W=window.innerWidth,H=window.innerHeight;
  // lista w zasięgu ekranu: liczona od nowa po przesunięciu widoku o 120 m, po zmianie przybliżenia o 1/4 i po nowych danych
  if(sgViewAt.v!==signs.v||!(scaleCur>=sgViewAt.s*.8&&scaleCur<=sgViewAt.s*1.25)||dist(sgViewAt.lat,sgViewAt.lon,cam.lat,cam.lon)>120){
    const items=sgItems(),Rv=Math.min(6000,.9*Math.max(W,H)/scaleCur+300),cl=Math.cos(rad(cam.lat)),cc=Math.cos(rad(car.lat)),L=[];
    for(const it of items){
      if(!sigShow(it.kind)||sgMinS(it.kind)>scaleCur*1.3)continue;
      const dy=(it.lat-cam.lat)*111195,dx=(it.lon-cam.lon)*111195*cl,d2=dy*dy+dx*dx;if(d2<Rv*Rv)L.push([d2,it]);
    }
    L.sort((a,b)=>a[0]-b[0]);
    const V=L.slice(0,700).map(([,it])=>{const dy=(it.lat-car.lat)*111195,dx=(it.lon-car.lon)*111195*cc;return [(SG_TIER[it.kind]===0?0:1e12)+dy*dy+dx*dx,it]});
    V.sort((a,b)=>a[0]-b[0]);sgViewL=V.map(x=>x[1]);sgViewAt={v:signs.v,s:scaleCur,lat:cam.lat,lon:cam.lon};   // pierwszeństwo: ważniejsze rodzaje, potem bliżej auta
  }
  const C=[],on=q=>q.x>=-20&&q.x<=W+20&&q.y>=-20&&q.y<=H+20,uOf=q=>Math.max(5.5,Math.min(9,7.5*q.k)),M=100*scaleCur+40,G=sgGap();
  for(const it of sgViewL){
    if(sgMinS(it.kind)>scaleCur)continue;
    if(!it.m){if(rSignIds.has(it.id))continue;const q=proj(it.lat,it.lon);if(q&&on(q))C.push({k:it.kind,x:q.x,y:q.y,u:uOf(q),key:it.id});continue}
    const qc=proj(it.lat,it.lon);if(!qc||qc.x<-M||qc.x>W+M||qc.y<-M||qc.y>H+M)continue;
    const u=uOf(qc);let ext=0,qs=null;
    if(it.m.length>1&&it.rad*scaleCur*Math.max(1,qc.k)*1.15>=u*3.2){qs=it.m.map(o=>proj(o.lat,o.lon));for(const q of qs){if(!q){ext=1e9;break}ext=Math.max(ext,Math.hypot(q.x-qc.x,q.y-qc.y))}}
    if(ext<u*(SGP.prev.has(it.id)?3.6:3.2)){   // światła skrzyżowania blisko siebie na ekranie: jedna ikona na środku (próg z zapasem – bez przeskakiwania przy drobnych zmianach przybliżenia)
      if(on(qc)&&!it.m.some(o=>rSignIds.has(o.id)))C.push({k:'lights',x:qc.x,y:qc.y,u,key:it.id});   // skrzyżowanie na trasie ma już ikonę przy trasie
      continue;
    }
    for(let i=0;i<it.m.length;i++){const o=it.m[i],q=qs[i];if(q&&!rSignIds.has(o.id)&&on(q))C.push({k:'lights',x:q.x,y:q.y,u:uOf(q),key:o.id})}
  }
  for(const c of C)if(SGP.prev.has(c.key)&&sgFree(c.k,c.x,c.y,c.u,c.key,G))out.push(c);    // najpierw te, które już są na ekranie
  for(const c of C)if(!SGP.prev.has(c.key)&&sgFree(c.k,c.x,c.y,c.u,c.key,G))out.push(c);
  return out;
}
"""
i0=s.index("function drawAreaSigns(){")
i1=s.index("// Wersja 165: stałe rzutowania (rozmiar ekranu i warstwy mapy, sinusy obrotu i nachylenia) liczymy raz na klatkę")
old=s[i0:i1]
assert 'drawSignIcon(sg.kind,q.x,q.y' in old and old.count('function ')==1,old.count('function ')
s=s[:i0]+NEW+s[i1:]
i0=s.index("function drawRouteSigns(){");i1=s.index("function signCheck(p){")
assert 0<i1-i0<2500 and s[i0:i1].count('function ')==1;s=s[:i0]+s[i1:]   # dawne rysowanie znaków na trasie – zastąpione przez placeRouteSigns
rep("""  drawAreaSigns();drawRouteSigns();""","""  try{drawSignsAll()}catch(e){errNote('znaki na mapie',e)}   // Wersja 209: znaki i światła bez nakładania się""")
assert 'drawSignIcon(' in s and s.count('drawSignIcon(')==2,s.count('drawSignIcon(')
rep('<span id="ver">wersja 208<','<span id="ver">wersja 209<')
open(dst,'w').write(s);print('zapisano',dst)
