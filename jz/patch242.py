# Wersja 242: bez mgły w widoku 3D – mapa sięga do górnej krawędzi ekranu (prośba: „Połowa ekranu jest przykryta jak za mgłą, usuń to w całości”).
# Dotąd: płótno mapy ma skończony rozmiar, więc w 3D jego daleki brzeg wypadał na ⅕–⅓ wysokości ekranu (przy prędkości i w „3D+” niżej),
# a nad nim i pod nim leżała mgła – razem z niebem zakrywała górne 33–40% ekranu (zawsze co najmniej 7% + 60 px).
# Teraz pod szczegółowym płótnem leży drugie – „dalsza mapa” (#vfar): ten sam obszar ×4 w każdą stronę, w mniejszej rozdzielczości, wysunięty przed auto.
# Na zdjęciach lotniczych – zdjęcia z grubszego poziomu kafelków (najwyżej 64; tuż za brzegiem szczegółowej mapy poziom ostrzej, najwyżej 25), na rysowanej mapie – tereny, wody, budynki (płasko), drogi i tory
# (szczegółowe dane i tło z-12). W perspektywie daleka mapa jest i tak mocno zmniejszona, więc niższa rozdzielczość nie razi.
# Mgły nad mapą nie ma wcale; niebo tylko nad brzegiem dalszej mapy, jeśli w ogóle jest widoczny (zwykle ponad ekranem), z wąskim (14 px) przejściem.
# Bryły 3D (budynki, drzewa, budowle) jak dotąd znikają łagodnie przy brzegu szczegółowej mapy; nazwy miejscowości i pogoda na trasie – aż do nieba.
# Linia trasy w widoku kierowcy nie blednie już w oddali („w mgle”); pogoda „mgła” nie zasnuwa już górnej połowy ekranu (zostaje plakietka i ostrzeżenie).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
# --- HTML i CSS
rep("""<div id="view"><div id="rot"><div id="map"></div><canvas id="vmap"></canvas></div><div id="sky"></div></div>""",
"""<div id="view"><div id="rot"><div id="map"></div><canvas id="vfar"></canvas><canvas id="vmap"></canvas></div><div id="sky"></div></div>""")
rep("""#vmap{opacity:0;position:absolute;left:0;top:0;width:100%;height:100%;display:none;transform-origin:50% 50%;will-change:transform}""",
"""#vmap{opacity:0;position:absolute;left:0;top:0;width:100%;height:100%;display:none;transform-origin:50% 50%;will-change:transform}
#vfar{opacity:0;position:absolute;left:0;top:0;width:100%;height:100%;display:none;transform-origin:50% 50%;will-change:transform;pointer-events:none}   /* Wersja 242: dalsza mapa pod szczegółową (widok 3D) */""")
# --- niebo zamiast mgły
rep("""const SKYF=[.1,.2,.35,.5,.7,.85],SKYP=1.9,SKYTOP=""","""const SKYP=1.9,SKYB=14,SKYTOP=""")
i=s.find("function skyGrad(yf,L,hz,top,ga){");j=s.find("window.__sky=()=>",i);assert i>0 and j>i
s=s[:i]+"""function skyGrad(hz,nt){   // Wersja 242: niebo tylko nad brzegiem mapy – u góry błękit (nocą granat), przy brzegu jaśniej, pod brzegiem 14 px przejścia w mapę (bez mgły nad mapą)
  const top=nt?SKYTOP.night:SKYTOP.day,hc=nt?[52,62,90]:[226,233,240],c=(a,al)=>'rgba('+a[0]+','+a[1]+','+a[2]+','+al+')';
  return 'linear-gradient(180deg,'+c(top,1)+' 0px,'+c(hc,1)+' '+hz+'px,'+c(hc,0)+' '+(hz+SKYB)+'px)';
}
"""+s[j:]
rep("""window.__sky=()=>({edge:skyE,y:skyY,q:skyQ,L:skyL});""","""var skyHz=-1;   // Wersja 242: górny brzeg mapy na ekranie (nad nim niebo); -1 – mapa sięga ponad ekran
window.__sky=()=>({edge:skyE,y:skyY,q:skyQ,L:skyL,hz:skyHz});""")
rep("""const skyA=y=>skyY<0?0:y<=skyQ?1:y>=skyQ+skyL?0:Math.pow(1-(y-skyQ)/skyL,SKYP);   // krycie mgły na wysokości ekranu y (0 = brak, 1 = pełne)""",
"""const skyA=y=>skyY<0?0:y<=skyQ?1:y>=skyQ+skyL?0:Math.pow(1-(y-skyQ)/skyL,SKYP);   // zanikanie brył 3D przy brzegu szczegółowej mapy (0 = widać, 1 = znikło) – Wersja 242: już tylko bryły, mapa nie
const skyH=y=>skyHz<0?0:y<=skyHz?1:y>=skyHz+SKYB?0:1-(y-skyHz)/SKYB;   // Wersja 242: niebo na wysokości ekranu y (1 = nad brzegiem mapy)""")
i=s.find("function skyUpd(tx,ty,k,S){");j=s.find("// ---- płótno mapy przed kamerą (widok 3D) ----",i);assert i>0 and j>i
s=s[:i]+"""function skyUpd(tx,ty,k,S,F){   // F – dalsza mapa {tx,ty,k} albo null
  const el=$('sky');
  if(!el||!tiltDeg){skyY=-1;skyHz=-1;return}
  {const te=tiltE();el.style.opacity=te<14?(Math.max(0,te-2)/12).toFixed(2):''}   // w locie do płaskiego widoku (i z niego) niebo wygasa razem z nachyleniem – bez nagłego zniknięcia
  const H=window.innerHeight,now=performance.now(),e=skyEdge(tx,ty,k,S),yMin=H*.07;
  skyE=e;
  // pas zanikania brył 3D przy brzegu szczegółowej mapy (jak dotąd); samej mapy już nie przesłania
  const yt=isNaN(e)?yMin:Math.max(yMin,Math.min(H*.6,e+6));
  if(skyY<0||yt>=skyY)skyY=yt;else skyY+=(yt-skyY)*(1-Math.exp(-Math.min(2000,now-skyT)/1200));
  skyT=now;skyQ=Math.round(skyY);skyL=Math.max(60,Math.round((cyCur*H-skyQ)*.2));
  // niebo: tylko nad brzegiem mapy – dalszej, gdy jest (zwykle ponad ekranem, więc nieba nie ma), inaczej szczegółowej
  const eh=F?skyEdge(F.tx,F.ty,F.k,S):e,hz=isNaN(eh)?(F?-1:Math.round(yMin)):eh<=0?-1:Math.round(Math.min(H*.6,eh+2));
  skyHz=hz;
  const key=hz+'|'+(night?1:0);
  if(key===skyKey)return;
  skyKey=key;
  if(hz<0){el.style.height='0px';el.style.background='none';return}
  el.style.height=(hz+SKYB)+'px';
  el.style.background=skyGrad(hz,night);
}
"""+s[j:]
# --- dalsza mapa
rep("""  try{skyUpd(-k*vd.s*e,k*vd.s*n,k,S)}catch(er){errNote('niebo',er)}
}""","""  let FT=null;try{FT=farUpd(cam,now,S)}catch(er){errNote('dalsza mapa',er)}   // Wersja 242
  try{skyUpd(-k*vd.s*e,k*vd.s*n,k,S,FT)}catch(er){errNote('niebo',er)}
}
// ================= Wersja 242: dalsza mapa w widoku 3D (zamiast mgły) =================
// Szczegółowe płótno (#vmap) ma skończony rozmiar, więc w 3D jego daleki brzeg leżał na ekranie – dotąd zakrywała go mgła (czasem do połowy ekranu).
// Pod nim leży drugie płótno (#vfar): obszar ×FAR_F w każdą stronę, w mniejszej rozdzielczości, wysunięte przed auto (tylny brzeg tuż za autem).
// Przemalowujemy je rzadko: gdy kamera odjedzie o 10% jego boku, skala zmieni się o ponad 25–40%, kierunek o ponad 15°, zmienią się dane, noc albo dojdą brakujące zdjęcia.
const FAR_F=4;
var farCtx=null,farQ=1,vdFar=null,farT=0,farOn=false,farMissT=0,farNeed=true;
const farQw=()=>Math.min(1.5,window.devicePixelRatio||1,Math.max(1,vq));   // gęstość dalszego płótna (px płótna na px CSS): najwyżej 1,5 – w perspektywie i tak jest mocno zmniejszone
function sizeFar(){const c=$('vfar'),S=$('rot').clientWidth;if(!c||!S)return;farQ=farQw();c.width=c.height=Math.round(S*farQ);farCtx=c.getContext('2d');vdFar=null}
function farShift(S){   // środek dalszego płótna względem kamery [px ekranu: wschód, północ] – w stronę „góry ekranu”, tylny brzeg ok. 0,2 boku płótna za autem
  const b=rad(-rotV()),d=FAR_F*S/2-Math.max(260,S*.2);
  return [d*Math.sin(b),d*Math.cos(b)];
}
function farVec(c,cam,sF,S,s,pal){   // rysowana mapa, uproszczona: tereny, wody, budynki (płasko), drogi z obrysem, tory – z tła z-12 i ze szczegółowych danych
  const lw=k=>Math.max(1.4,rw(k,s))/s,cw=2.2/s;   // szerokości w metrach jak na szczegółowej mapie (w perspektywie i tak maleją)
  const set=(Q,lat,lon,bb)=>{
    const ox=(cam.lon-lon)*111195*Math.cos(rad(lat)),oy=(cam.lat-lat)*111195;
    c.save();c.translate(S/2,S/2);c.scale(sF,-sF);c.translate(-ox,-oy);c.lineCap='round';c.lineJoin='round';
    if(bb){c.fillStyle=pal.bg;c.fillRect(bb[0],bb[1],bb[2]-bb[0],bb[3]-bb[1])}   // szczegółowy obszar od czystego tła (bez „duchów” z tła z-12)
    for(const k of TERR)if(Q[k]&&pal[k]){c.fillStyle=pal[k];c.fill(Q[k])}
    if(Q.park){c.fillStyle=pal.park;c.fill(Q.park)}
    if(Q.water){c.fillStyle=pal.water;c.fill(Q.water)}
    if(Q.wline){c.strokeStyle=pal.water;c.lineWidth=3/s;c.stroke(Q.wline)}
    if(Q.bld&&sF>=.12){c.fillStyle=pal.bld;c.fill(Q.bld)}
    const ks=['rs','tr','sc','pr','mwl','mw'].filter(k=>Q[k]&&!(k==='rs'&&sF<.25));
    for(const k of ks){c.strokeStyle=k==='mw'||k==='mwl'?pal.csMw:k==='pr'?pal.csPr:k==='sc'?pal.csSc:pal.casing;c.lineWidth=lw(k)+cw;c.stroke(Q[k])}
    for(const k of ks){c.strokeStyle=roadFill(k,pal,night);c.lineWidth=lw(k);c.stroke(Q[k])}
    if(Q.rail){c.strokeStyle=night?'#6f7a96':'#a3a9b3';c.lineWidth=2.4/s;c.stroke(Q.rail)}
    c.restore();
  };
  if(wideD&&wideD.P)set(wideD.P,wideD.lat,wideD.lon,null);
  if(vecData&&vecData.P)set(vecData.P,vecData.lat,vecData.lon,wideD?vecData.bb:null);
}
function farOrto(c,cam,sF,S,kx,cpx,cpy){   // zdjęcia lotnicze: jeden poziom kafelków (najwyżej 64) na całe płótno; brakujące – wycinek wczytanego grubszego kafelka
  const cl=kx/111195,tf=(lat,lon,n)=>[(lon+180)/360*n,(1-Math.log(Math.tan(rad(lat))+1/Math.cos(rad(lat)))/Math.PI)/2*n];
  const B=[cam.lon-S/2/sF/kx,cam.lon+S/2/sF/kx,cam.lat-S/2/sF/111195,cam.lat+S/2/sF/111195];
  const rng=z=>{const n=2**z,a=tf(B[3],B[0],n),q=tf(B[2],B[1],n);return [Math.floor(a[0]),Math.floor(q[0]),Math.floor(a[1]),Math.floor(q[1])]};
  let z=Math.max(6,Math.min(18,Math.ceil(Math.log2(156543.03*cl*sF*farQ)-.15))),R;
  for(;;){R=rng(z);if((R[1]-R[0]+1)*(R[3]-R[2]+1)<=64||z<=6)break;z--}
  const n=2**z,lonOf=x=>x/n*360-180,latOf=y=>Math.atan(Math.sinh(Math.PI*(1-2*y/n)))*180/Math.PI,keys=[],want=[],D=[];
  for(let y=R[2];y<=R[3];y++)for(let x=R[0];x<=R[1];x++){
    const w0=lonOf(x),w1=lonOf(x+1),n0=latOf(y),n1=latOf(y+1);
    if(w1<ORTO_BB[0]||w0>ORTO_BB[2]||n0<ORTO_BB[1]||n1>ORTO_BB[3])continue;   // poza zasięgiem zdjęć
    const dx=S/2+sF*(w0-cam.lon)*kx,dy=S/2-sF*(n0-cam.lat)*111195,dw=sF*(w1-w0)*kx,dh=sF*(n0-n1)*111195,k=z+'/'+x+'/'+y;
    keys.push(k);
    const o=ortoTile(z,x,y,false);
    if(o&&o.st===1){D.push([o.img,0,0,256,256,dx,dy,dw,dh]);continue}
    if(!o||o.st!==2)want.push({x,y,k,d:Math.hypot(dx+dw/2-cpx,dy+dh/2-cpy)});
    for(let d=1;d<=5&&z-d>=0;d++){const ax=x>>d,ay=y>>d,p=ortoTile(z-d,ax,ay,false);
      if(p&&p.st===1){const f=256/(1<<d);D.push([p.img,(x-(ax<<d))*f,(y-(ay<<d))*f,f,f,dx,dy,dw,dh]);keys.push((z-d)+'/'+ax+'/'+ay);break}}
  }
  const wf=[];
  if(z<18){   // ostrzejsze kafelki (poziom wyżej) tuż za brzegiem szczegółowej mapy – tam przejście ostrości byłoby najbardziej widoczne
    const zf=z+1,nf=2**zf,bh=rad(-rotV()),gx=cpx+Math.sin(bh)*S*.95/FAR_F,gy=cpy-Math.cos(bh)*S*.95/FAR_F,hh=S*.62/FAR_F;
    const ll=(px,py)=>[cam.lon+(px-S/2)/sF/kx,cam.lat-(py-S/2)/sF/111195],p0=ll(gx-hh,gy-hh),p1=ll(gx+hh,gy+hh),ta=tf(p0[1],p0[0],nf),tb=tf(p1[1],p1[0],nf);
    const RF=[Math.floor(ta[0]),Math.floor(tb[0]),Math.floor(ta[1]),Math.floor(tb[1])],lof=x=>x/nf*360-180,laf=y=>Math.atan(Math.sinh(Math.PI*(1-2*y/nf)))*180/Math.PI;
    if((RF[1]-RF[0]+1)*(RF[3]-RF[2]+1)<=25)for(let y=RF[2];y<=RF[3];y++)for(let x=RF[0];x<=RF[1];x++){
      const w0=lof(x),w1=lof(x+1),n0=laf(y),n1=laf(y+1);
      if(w1<ORTO_BB[0]||w0>ORTO_BB[2]||n0<ORTO_BB[1]||n1>ORTO_BB[3])continue;
      const dx=S/2+sF*(w0-cam.lon)*kx,dy=S/2-sF*(n0-cam.lat)*111195,dw=sF*(w1-w0)*kx,dh=sF*(n0-n1)*111195,k=zf+'/'+x+'/'+y;
      keys.push(k);const o=ortoTile(zf,x,y,false);
      if(o&&o.st===1)wf.push([o.img,0,0,256,256,dx,dy,dw,dh]);else if(!o||o.st!==2)want.push({x,y,z:zf,k,d:Math.hypot(dx+dw/2-cpx,dy+dh/2-cpy)-1e4});   // te zamawiamy najpierw
    }
  }
  c.save();c.imageSmoothingEnabled=true;try{c.imageSmoothingQuality='high'}catch(e){}
  for(const t of D.concat(wf)){try{c.drawImage(t[0],t[1],t[2],t[3],t[4],t[5]-.3,t[6]-.3,t[7]+.6,t[8]+.6)}catch(e){}}   // 0,3 px zakładki – bez szczelin; ostrzejsze na wierzchu
  if(night&&D.length){c.fillStyle='rgba(6,10,26,.45)';c.beginPath();for(const t of D)c.rect(t[5]-.3,t[6]-.3,t[7]+.6,t[8]+.6);c.fill('nonzero')}   // nocą przyciemnione jak szczegółowe
  c.restore();
  want.sort((a,b)=>a.d-b.d);for(const q of want.slice(0,48))ortoTile(q.z||z,q.x,q.y,true);   // najpierw ostrzejsze za brzegiem, potem najbliższe autu
  return {keys,z,miss:want.map(q=>q.k)};
}
function paintFar(cam,S){   // cam – środek dalszego płótna
  const c=farCtx,s=scaleCur,sF=s/FAR_F,kx=111195*Math.cos(rad(cam.lat)),pal=themePal(PAL[night?'night':'day']),orto=!!(ortoOn&&ortoFull);
  c.setTransform(farQ,0,0,farQ,0,0);
  c.fillStyle=orto?(night?'#20252b':'#5d6456'):pal.bg;c.fillRect(0,0,S,S);   // jak pod szczegółowymi zdjęciami / tło rysowanej mapy
  let keys=null,miss=null,z=null;
  if(orto){const sh=farShift(S),r=farOrto(c,cam,sF,S,kx,S/2-sh[0]/FAR_F,S/2+sh[1]/FAR_F);keys=r.keys;miss=r.miss;z=r.z}
  else farVec(c,cam,sF,S,s,pal);
  vdFar={cam,s:sF,kx,night,rot:rotV(),orto,data:vecData,wide:wideD,dmk:dmK,keys,miss,z};
  $('vfar').style.opacity=1;
}
function farUpd(cam,now,S){   // co klatkę (z drawVec): czy dalsza mapa jest potrzebna, rzadkie przemalowanie, położenie; zwraca {tx,ty,k} dla nieba albo null
  const el=$('vfar');if(!el)return null;
  const on=!!(vec&&vd&&tiltDeg>8&&tiltE()>12&&scaleCur>=.3&&!window.__noFar);   // w 2D i przy dużym oddaleniu szczegółowa mapa wystarcza
  if(on){if(isNaN(skyE)||skyE>-60)farNeed=true;else if(skyE<-160)farNeed=false}   // potrzebna, gdy brzeg szczegółowej mapy jest (albo zaraz będzie) na ekranie – w poziomie i przy małym nachyleniu zwykle nie jest
  if(!on||!farNeed){if(farOn){farOn=false;el.style.display='none'}return null}
  if(!farOn){farOn=true;el.style.display='block'}
  if(!farCtx||el.width!==Math.round(S*farQw()))sizeFar();
  if(!farCtx)return null;
  const sh=farShift(S),orto=!!(ortoOn&&ortoFull);
  if(!orto&&now>farMissT){farMissT=now+3000;try{loadWide({lat:cam.lat+sh[1]/scaleCur/111195,lon:cam.lon+sh[0]/scaleCur/vf.kx},.29)}catch(e){}}   // rysowana: tło z-12 wokół dalszej mapy (drogi główne, tereny, wody)
  let need=!vdFar||vdFar.night!==night||vdFar.orto!==orto||(!orto&&(vdFar.data!==vecData||vdFar.wide!==wideD||vdFar.dmk!==dmK));
  if(!need){
    const ex=(cam.lon-vdFar.cam.lon)*vdFar.kx*scaleCur,ey=(cam.lat-vdFar.cam.lat)*111195*scaleCur,k=scaleCur/(vdFar.s*FAR_F),dr=Math.abs(((rotV()-vdFar.rot)%360+540)%360-180);
    if(Math.hypot(ex+sh[0],ey+sh[1])>S*FAR_F*.1||k<.75||k>1.4||dr>15)need=true;   // dalsza mapa sięga z dużym zapasem (do ok. 3,8 boku szczegółowej) – przemalowanie rzadko
    else if(orto&&vdFar.miss&&vdFar.miss.length&&vdFar.ov!==ortoVer){vdFar.ov=ortoVer;for(const q of vdFar.miss){const o=ORTO.get(q);if(o&&o.st===1){need=true;break}}}   // doszły brakujące zdjęcia
  }
  if(need&&now-farT>(vdFar?450:0)&&now-lastVt>30){paintFar({lat:cam.lat+sh[1]/scaleCur/111195,lon:cam.lon+sh[0]/scaleCur/vf.kx},S);farT=now}
  if(!vdFar)return null;
  if(vdFar.keys)for(const q of vdFar.keys){const o=ORTO.get(q);if(o)o.u=now}   // kafelki dalszej mapy „w użyciu” – porządki w pamięci zdjęć ich nie wyrzucą
  const kF=scaleCur/vdFar.s,e=(cam.lon-vdFar.cam.lon)*vdFar.kx,n=(cam.lat-vdFar.cam.lat)*111195,tx=-scaleCur*e,ty=scaleCur*n;
  el.style.transform='translate('+tx.toFixed(1)+'px,'+ty.toFixed(1)+'px) scale('+kF.toFixed(4)+')';
  return {tx,ty,k:kF};
}""")
rep("""$('map').style.display=on?'none':'block';$('vmap').style.display=on?'block':'none';""","""$('map').style.display=on?'none':'block';$('vmap').style.display=on?'block':'none';if(!on){$('vfar').style.display='none';farOn=false}""")
# --- nazwy miejscowości i pogoda na trasie: aż do nieba (dotąd znikały w mgle)
rep("""q.fa=skyA(q.y);if(q.fa>.8)continue;""","""q.fa=skyH(q.y);if(q.fa>.8)continue;""")
rep("""q.y<y0-30||q.y>y1+30||skyA(q.y)>.8)continue;""","""q.y<y0-30||q.y>y1+30||skyH(q.y)>.8)continue;""")
# --- trasa nie blednie w oddali
rep("""const dm=dmA>.02,fadeA=r=>dm?Math.max(.22,Math.min(1,(r.ks/r.n-.26)/.5)):1;   // widok kierowcy: daleka część trasy blednie w mgle""",
"""const dm=dmA>.02,fadeA=()=>1;   // Wersja 242: daleka część trasy już nie blednie (dawniej „w mgle” widoku kierowcy)""")
# --- pogoda „mgła” bez zasłony na górnej połowie ekranu
rep("""  if(kd==='mgła'){const g=mx.createLinearGradient(0,0,0,H*.55);g.addColorStop(0,'rgba(210,216,224,.55)');g.addColorStop(1,'rgba(210,216,224,0)');mx.fillStyle=g;mx.fillRect(0,0,W,H*.55);return}""",
"""  if(kd==='mgła'){drawWx.t=0;return}   // Wersja 242: bez szarej zasłony na górnej połowie ekranu (prognozę mgły pokazuje plakietka i ostrzeżenie na trasie)""")
rep("""Widok kierowcy podczas trasy (szersze drogi, mgła, strzałki na trasie)""","""Widok kierowcy podczas trasy (szersze drogi, strzałki na trasie)""")
rep("""['skyUpd','niebo']];""","""['skyUpd','niebo'],['paintFar','dalsza mapa'],['farUpd','dalsza mapa']];""")
rep('<span id="ver">wersja 241<','<span id="ver">wersja 242<')
open(dst,'w').write(s);print('zapisano',dst)
