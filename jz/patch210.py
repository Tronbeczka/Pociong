# Wersja 210: porządek wszystkich małych ikonek na mapie – fotoradary, zdarzenia, znaki i światła, parkingi i stacje w jednym układzie bez nakładania się;
# ikonki omijają znaki przejazdów kolejowych, ich etykiety i szpilki; wszystkie ikonki z gotowych obrazków
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:90]);s=s.replace(a,b)
def cut(a,b,new,keep_b=True):   # zastąp tekst od a (włącznie) do b (bez b)
    global s
    assert s.count(a)==1,('a',s.count(a),a[:80]);i0=s.index(a);i1=s.index(b,i0);assert i1>i0
    s=s[:i0]+new+s[i1:]
# 1) gotowe obrazki dowolnych ikonek
cut("function sgSprite(kind,u){","const SG_TIER=",r"""function icSprite(key,u,draw,arg){   // gotowy obrazek ikonki: draw(c,u,arg) rysuje ją na płótnie c wokół punktu (0,0)
  const uq=Math.round(u*4)/4,r=Math.min(2,window.devicePixelRatio||1),k=key+'|'+uq+'|'+r;let sp=SG_SPR.get(k);if(sp)return sp;
  if(SG_SPR.size>400)SG_SPR.clear();
  const half=Math.ceil(uq*1.45+3),cv=document.createElement('canvas');cv.width=cv.height=Math.ceil(2*half*r);
  const c=cv.getContext('2d');c.setTransform(r,0,0,r,0,0);c.translate(half,half);draw(c,uq,arg);
  sp={cv,half,r};SG_SPR.set(k,sp);return sp;
}
function icPut(sp,x,y){const r=sp.r;mx.drawImage(sp.cv,Math.round((x-sp.half)*r)/r,Math.round((y-sp.half)*r)/r,sp.cv.width/r,sp.cv.height/r)}
function sgSprite(kind,u){return icSprite(kind,u,sgGfx,kind)}
function sgGfx(c,u,kind){drawSignIcon(kind,0,0,u,c)}
function sgPut(kind,x,y,u){icPut(sgSprite(kind,u),x,y)}
""")
# 2) wspólna siatka miejsc (prostokąty dowolnej wielkości) i rysowanie wszystkich ikonek
cut("// czy ikona mieści się bez nakładania na postawione (odstęp G px","// znaki na trasie: tuż za prawym brzegiem jezdni",r"""// czy prostokąt ikonki mieści się bez nakładania na postawione (odstęp G px; ikonka widoczna w poprzedniej klatce – o 2,5 px mniej); jeśli tak – zajmuje miejsce.
// Wersja 210: siatka trzyma prostokąty dowolnej wielkości (np. fotoradar z podpisem, etykieta przejazdu) – każdy w każdej komórce, na którą zachodzi.
function sgFreeBox(x0,y0,x1,y1,key,G){
  const g=key!=null&&SGP.prev.has(key)?Math.max(.5,G-2.5):G,CS=40,a0=Math.floor((x0-g)/CS),a1=Math.floor((x1+g)/CS),b0=Math.floor((y0-g)/CS),b1=Math.floor((y1+g)/CS);
  for(let i=a0;i<=a1;i++)for(let j=b0;j<=b1;j++){const a=SGP.G.get(i*8192+j);if(a)for(const p of a)if(x0-g<p[2]&&x1+g>p[0]&&y0-g<p[3]&&y1+g>p[1])return false}
  sgOcc(x0,y0,x1,y1);if(key!=null)SGP.cur.add(key);return true;
}
function sgOcc(x0,y0,x1,y1){const CS=40,b=[x0,y0,x1,y1];for(let i=Math.floor(x0/CS);i<=Math.floor(x1/CS);i++)for(let j=Math.floor(y0/CS);j<=Math.floor(y1/CS);j++){const k=i*8192+j;let a=SGP.G.get(k);if(!a)SGP.G.set(k,a=[]);a.push(b)}}
function sgFree(kind,x,y,u,key,G){const b=SG_BOX[kind]||SG_BOX.lights;return sgFreeBox(x+b[0]*u-.6,y+b[1]*u-.6,x+b[2]*u+.6,y+b[3]*u+.6,key,G)}
function sgPlaceAll(C,G){   // najpierw ikonki widoczne w poprzedniej klatce (bez migania), potem nowe – w kolejności pierwszeństwa
  const out=[];
  for(const c of C)if(SGP.prev.has(c.key)&&sgFreeBox(c.box[0],c.box[1],c.box[2],c.box[3],c.key,G))out.push(c);
  for(const c of C)if(!SGP.prev.has(c.key)&&sgFreeBox(c.box[0],c.box[1],c.box[2],c.box[3],c.key,G))out.push(c);
  return out;
}
// ================= Wersja 210: porządek wszystkich małych ikonek na mapie =================
// Fotoradary, zdarzenia (wypadek, policja, awaria przejazdu…), znaki i światła oraz parkingi i stacje mają jeden wspólny układ bez nakładania się (dotąd
// tylko znaki i światła). Kolejność przydziału miejsca: fotoradary (najpierw na trasie, potem bliższe autu), zdarzenia (bliższe najpierw), potem znaki przejazdów
// kolejowych, ich etykiety i szpilki (zajmują miejsce – drobne ikonki ich nie zasłaniają; same są rysowane jak dawniej), podpisy odcinkowego pomiaru (tylko gdy
// jest na nie miejsce), znaki na trasie, parkingi i stacje przy trasie (przy oddaleniu rzadziej), na końcu znaki i światła z okolicy. Ikonki to gotowe obrazki.
function drawSignsAll(){
  SGP.prev=SGP.cur;SGP.cur=new Set();SGP.G.clear();
  const CA=placeCams(),EV=placeEvents();
  for(const b of SGP.obs||[])sgOcc(b[0],b[1],b[2],b[3]);SGP.obs=null;   // znaki przejazdów, ich etykiety i szpilki (liczone w drawMarkers)
  for(const it of CA)if(it.lab){const w=camLabW(it.lab)/2+2.5;if(!sgFreeBox(it.x-w,it.y+it.u+2.5,it.x+w,it.y+it.u+16.5,null,0))it.lab=null}   // podpis fotoradaru tylko, gdy nie wchodzi na przejazd i jego etykietę
  const R=placeRouteSigns(),PO=placePoi(),A=placeAreaSigns();
  for(const it of A)sgPut(it.k,it.x,it.y,it.u);
  for(const it of PO)icPut(icSprite('poi:'+it.kind,it.u,poiGfx,it.kind),it.x,it.y);
  for(let i=R.length-1;i>=0;i--){const it=R[i];sgPut(it.k,it.x,it.y,it.u)}   // trasa nad okolicą
  for(const it of EV)icPut(icSprite('ev:'+it.ty,it.u,evGfx,it.ty),it.x,it.y);
  for(const it of CA){icPut(icSprite(it.avg?'cam:a':'cam:f',it.u,camGfx,it.avg),it.x,it.y);if(it.lab)camLab(it)}
  SGP.last={r:R.length,a:A.length,c:CA.length,e:EV.length,p:PO.length};
}
function camGfx(c,u,avg){c.beginPath();c.arc(0,0,u,0,6.2832);c.fillStyle=avg?'#e65100':'#c62828';c.fill();c.lineWidth=Math.max(2,u*.2);c.strokeStyle='#fff';c.stroke();icoDraw(c,'cam',0,0,u*1.25,'#fff',Math.max(1.8,2*u/12))}
const CAMLW=new Map();
function camLabW(t){let w=CAMLW.get(t);if(w==null){mx.save();mx.font='700 11px '+FONT_UI;w=mx.measureText(t).width;mx.restore();CAMLW.set(t,w)}return w}
function camLab(it){   // podpis: odcinkowy pomiar prędkości (początek / koniec odcinka)
  mx.save();mx.translate(it.x,it.y);mx.font='700 11px '+FONT_UI;mx.textAlign='center';mx.textBaseline='top';mx.lineWidth=3.5;mx.lineJoin='round';
  mx.strokeStyle='rgba(255,255,255,.95)';mx.strokeText(it.lab,0,it.u+3);mx.fillStyle='#bf360c';mx.fillText(it.lab,0,it.u+3);mx.restore();
}
function placeCams(){
  if(!cams.length||!$('camShow').checked||!vf)return [];
  const W=window.innerWidth,H=window.innerHeight,far=scaleCur<.03,car=vf.car||last,cl=car?Math.cos(rad(car.lat)):1,C=[];
  for(const c of cams){
    const q=proj(c.lat,c.lon);if(!q||q.x<-30||q.x>W+30||q.y<-30||q.y>H+30)continue;
    const onR=!!route&&routeHaz(c)===true;
    if(far&&!onR)continue;   // z daleka tylko te na trasie
    const u=Math.max(10,Math.min(16,12*q.k)),lab=c.avg&&q.k>.55?(c.role==='to'?'koniec odcinka':c.role==='from'?'początek odcinka':'odcinkowy pomiar'):null;
    const hw=u*1.1+.6,dy=car?(c.lat-car.lat)*111195:0,dx=car?(c.lon-car.lon)*111195*cl:0;
    C.push({x:q.x,y:q.y,u,avg:!!c.avg,lab,box:[q.x-hw,q.y-hw,q.x+hw,q.y+hw],key:'cam'+c.id,pr:(onR?0:1e12)+dy*dy+dx*dx});
  }
  C.sort((a,b)=>a.pr-b.pr);return sgPlaceAll(C,3);
}
function evGfx(c,u,ty){const T=EV_TYPES[ty];c.beginPath();c.arc(0,0,u,0,6.2832);c.fillStyle=T.col;c.fill();c.lineWidth=Math.max(2,u*.2);c.strokeStyle='#fff';c.stroke();icoDraw(c,T.ik,0,0,u*1.3,'#fff',Math.max(1.8,2.1*u/13))}
function placeEvents(){
  if(!vec&&!last)return [];if(!$('evShow').checked||!(vf||last))return [];
  const car=vf&&vf.car?vf.car:last,W=window.innerWidth,H=window.innerHeight,C=[];
  for(const e of evActive()){
    const d=dist(car.lat,car.lon,e.lat,e.lon);if(d>3000)continue;
    const q=proj(e.lat,e.lon);if(!q||q.x<-30||q.x>W+30||q.y<-30||q.y>H+30)continue;
    const u=Math.max(11,Math.min(18,13*q.k)),b=u*1.1+.6;
    C.push({x:q.x,y:q.y,u,ty:e.ty,box:[q.x-b,q.y-b,q.x+b,q.y+b],key:'ev'+e.id,pr:d});
  }
  C.sort((a,b)=>a.pr-b.pr);return sgPlaceAll(C,3);
}
function poiGfx(c,u,kind){
  c.beginPath();c.roundRect?c.roundRect(-u,-u,u*2,u*2,u*.4):c.rect(-u,-u,u*2,u*2);
  c.fillStyle=kind==='parking'?'#1a73e8':kind==='charge'?'#188038':'#e65100';c.fill();c.lineWidth=Math.max(1.4,u*.18);c.strokeStyle='#fff';c.stroke();
  c.fillStyle='#fff';c.font='700 '+Math.round(u*1.4)+'px '+FONT_NUM;c.textAlign='center';c.textBaseline='middle';
  c.fillText(kind==='parking'?'P':kind==='charge'?'⚡':'⛽',0,u*.06);
}
function placePoi(){   // parkingi i stacje przy trasie: najbliższe autu najpierw; przy oddaleniu rzadziej (jak znaki z okolicy)
  if(!poi.length||!route||!last)return [];
  const W=window.innerWidth,H=window.innerHeight,car=vf&&vf.car?vf.car:last,C=[];
  for(const o of poi){
    const d=dist(car.lat,car.lon,o.lat,o.lon);
    if(o.kind==='parking'&&d>1100)continue;
    if((o.kind==='fuel'||o.kind==='charge')&&d>1500)continue;
    const q=proj(o.lat,o.lon);if(!q||q.x<-20||q.x>W+20||q.y<-20||q.y>H+20)continue;
    const u=Math.max(7,Math.min(10.5,8.5*q.k)),b=u*1.1+.6;
    C.push({x:q.x,y:q.y,u,kind:o.kind,box:[q.x-b,q.y-b,q.x+b,q.y+b],key:'poi'+(o.id!=null?o.id:o.lat.toFixed(5)+','+o.lon.toFixed(5)),pr:d});
  }
  C.sort((a,b)=>a.pr-b.pr);return sgPlaceAll(C,sgGap());
}
""")
# 3) dawne rysowanie fotoradarów, zdarzeń i parkingów/stacji – teraz w drawSignsAll
cut("function drawCams(){","// ================= Pasek „co dalej na trasie”","// (Wersja 210: fotoradary rysuje drawSignsAll – placeCams, camGfx)\n")
cut("function drawEvents(){","$('evShow').onchange=","// (Wersja 210: zdarzenia rysuje drawSignsAll – placeEvents, evGfx)\n")
cut("function drawPoi(){","function signCheck(p){","// (Wersja 210: parkingi i stacje rysuje drawSignsAll – placePoi, poiGfx)\n")
# 4) etykieta przejazdu liczona osobno (przed ikonkami)
a="  if(rank&&rank.has(c.id)&&o.d>=35){   // przy samym przejeździe etykieta zasłaniałaby auto\n"
i0=s.index(a);i1=s.index("\n  mx.restore();\n}\n// etykiety przejazdów rysujemy",i0)
blk=s[i0:i1]
assert blk.count("XLAB.push(")==1 and blk.rstrip().endswith('}'),blk[-200:]
s=s[:i0]+s[i1+1:]   # z drawXMark znika tworzenie etykiety (zostaje mx.restore())
body=blk[len(a):].rstrip()
assert body.endswith('}');body=body[:-1].rstrip()
body=body.replace("XLAB.push(","return (")
body="\n".join(l[2:] if l.startswith("    ") else l for l in body.split("\n"))   # wcięcie jak w nowej funkcji
xlab="""function xLabOf(o,rank){   // Wersja 210: etykieta przejazdu (odległość, brak zapór, najbliższy pociąg) – liczona przed rysowaniem, żeby ikonki ją omijały
  const {x,y,k}=o.p,c=o.c,u=xU(k);
  if(!(rank&&rank.has(c.id)&&o.d>=35))return null;   // przy samym przejeździe etykieta zasłaniałaby auto
"""+body+"\n}\n"
s=s.replace("// etykiety przejazdów rysujemy po wszystkich znakach",xlab+"// etykiety przejazdów rysujemy po wszystkich znakach",1)
# 5) etykiety: najpierw miejsca (xLabPlace), potem rysowanie (drawXLabels)
OLD_LAB_HEAD="""function drawXLabels(){
  if(!XLAB.length)return;
  XLAB.sort((a,b)=>a.d-b.d);
  const placed=[];
  const W=window.innerWidth;
  mx.save();mx.textAlign='center';mx.textBaseline='top';mx.lineWidth=4;mx.lineJoin='round';
  for(const L of XLAB){
    if(L.x<-20||L.x>W+20||L.y<uiTopLim)continue;   // poza ekranem albo pod banerem/chipami   // znak poza ekranem
    const lh=Math.round(L.fs*1.25);mx.font='700 '+L.fs+'px '+FONT_UI;
    const IW=Math.round(L.fs*1.1+4);   // miejsce na ikonę przed tekstem
    let w=0;for(const [t,,ic] of L.lines)w=Math.max(w,mx.measureText(t).width+(ic?IW:0));
    const cx=Math.max(w/2+6,Math.min(W-w/2-6,L.x));   // przy brzegu ekranu napis się przesuwa, zamiast być ucięty
    const bx={x0:cx-w/2-5,x1:cx+w/2+5,y0:L.y-2,y1:L.y+lh*L.lines.length+2};
    if(placed.some(q=>bx.x0<q.x1&&bx.x1>q.x0&&bx.y0<q.y1&&bx.y1>q.y0))continue;
    placed.push(bx);
    L.lines.forEach("""
NEW_LAB_HEAD="""let XLABP=[];   // etykiety przejazdów z miejscem na ekranie (Wersja 210: liczone przed ikonkami, rysowane na końcu)
function xLabPlace(){
  XLABP=[];if(!XLAB.length)return [];
  XLAB.sort((a,b)=>a.d-b.d);
  const placed=[];
  const W=window.innerWidth;
  mx.save();
  for(const L of XLAB){
    if(L.x<-20||L.x>W+20||L.y<uiTopLim)continue;   // poza ekranem albo pod banerem/chipami   // znak poza ekranem
    const lh=Math.round(L.fs*1.25);mx.font='700 '+L.fs+'px '+FONT_UI;
    const IW=Math.round(L.fs*1.1+4);   // miejsce na ikonę przed tekstem
    let w=0;for(const [t,,ic] of L.lines)w=Math.max(w,mx.measureText(t).width+(ic?IW:0));
    const cx=Math.max(w/2+6,Math.min(W-w/2-6,L.x));   // przy brzegu ekranu napis się przesuwa, zamiast być ucięty
    const bx={x0:cx-w/2-5,x1:cx+w/2+5,y0:L.y-2,y1:L.y+lh*L.lines.length+2};
    if(placed.some(q=>bx.x0<q.x1&&bx.x1>q.x0&&bx.y0<q.y1&&bx.y1>q.y0))continue;
    placed.push(bx);XLABP.push({L,cx,lh,IW});
  }
  mx.restore();XLAB.length=0;return placed;
}
function drawXLabels(){
  if(!XLABP.length)return;
  mx.save();mx.textAlign='center';mx.textBaseline='top';mx.lineWidth=4;mx.lineJoin='round';
  for(const {L,cx,lh,IW} of XLABP){
    mx.font='700 '+L.fs+'px '+FONT_UI;
    L.lines.forEach("""
rep(OLD_LAB_HEAD,NEW_LAB_HEAD)
# koniec drawXLabels: XLAB.length=0 -> XLABP=[]
i0=s.index("function drawXLabels(){");i1=s.index("\n}\n",i0)
seg=s[i0:i1];assert seg.count("  mx.restore();XLAB.length=0;")==1
s=s[:i0]+seg.replace("  mx.restore();XLAB.length=0;","  mx.restore();XLABP=[];")+s[i1:]
# 6) drawMarkers: przejazdy liczone przed ikonkami, ikonki omijają ich znaki i etykiety
rep("""  try{drawSignsAll()}catch(e){errNote('znaki na mapie',e)}   // Wersja 209: znaki i światła bez nakładania się
  drawPoi();drawEvents();drawCams();drawFriends();drawWx();drawSeasonFx();
""","")
OLDK="""      xK.set(o.c.id,ok?(full?2:1):0);if(ok)acc.push({x:o.p.x,y:o.p.y,s:sep})}}
  for(const o of list){"""
NEWK="""      xK.set(o.c.id,ok?(full?2:1):0);if(ok)acc.push({x:o.p.x,y:o.p.y,s:sep})}}
  // Wersja 210: znaki przejazdów, ich etykiety i szpilki zajmują miejsce, zanim dostaną je drobne ikonki (fotoradary i zdarzenia mają pierwszeństwo przed nimi)
  try{xObst(list,xK,xRank)}catch(e){SGP.obs=null;errNote('miejsca przejazdów',e)}
  try{drawSignsAll()}catch(e){errNote('ikonki na mapie',e)}   // Wersja 209/210: fotoradary, zdarzenia, znaki, światła, parkingi i stacje bez nakładania się
  drawFriends();drawWx();drawSeasonFx();
  for(const o of list){"""
rep(OLDK,NEWK)
XOBST="""function xObst(list,xK,xRank){   // Wersja 210: prostokąty zajęte przez znaki przejazdów (trójkąt z „i” i kropka), ich etykiety i szpilki
  const W=window.innerWidth,H=window.innerHeight,B=[];
  for(const o of list){
    const {x,y,k}=o.p;if(x<-40||x>W+40||y<-40||y>H+40)continue;   // jak przy rysowaniu
    if(o.t===0){const m=xK.get(o.c.id);
      if(m===2){const u=xU(k);B.push([x-1.25*u-1,y-3.32*u-1.5,x+1.66*u+1,y+Math.max(3.5,u*.22)+1.5]);const L=xLabOf(o,xRank);if(L)XLAB.push(L)}
      else{const r=(m===1?5:3.2)+1.5;B.push([x-r,y-r,x+r,y+r])}}
    else if(o.t===2||o.t===3){const r=Math.max(10,Math.min(30,14*k));B.push([x-r*.9,y-r*2.65,x+r*.9,y+r*.3])}
    else if(o.t===4){const r=Math.max(7,Math.min(15,8*k))+4;B.push([x-r,y-r,x+r,y+r])}
  }
  for(const b of xLabPlace())B.push([b.x0,b.y0,b.x1,b.y1]);
  SGP.obs=B;
}
"""
s=s.replace("let XLABP=[];",XOBST+"let XLABP=[];",1)
# 7) po wczytaniu czcionek gotowe obrazki rysujemy od nowa (napisy na ikonkach)
rep(".then(()=>{vd=null}).catch(()=>{})})();",".then(()=>{vd=null;try{SG_SPR.clear();CAMLW.clear()}catch(e){}}).catch(()=>{})})();")
rep('<span id="ver">wersja 209<','<span id="ver">wersja 210<')
for f in ('drawCams(','drawEvents(','drawPoi('):assert s.count(f)==0,(f,s.count(f))
assert s.count('XLAB.push(')==1 and s.count('function xLabOf(')==1 and s.count('drawSignsAll()')>=1
open(dst,'w').write(s);print('zapisano',dst)
