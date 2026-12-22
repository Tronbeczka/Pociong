# Wersja 366: lista „Przed nami” – dotknięcie manewru (a także fotoradaru, korka, bramek) pokazuje to miejsce na mapie (jak w Mapach Google):
# kamera leci nad skrzyżowanie (widok z góry, ok. 220 m), po 16 s sama wraca do jazdy (albo od razu przyciskiem powrotu); przejazdy kolejowe –
# jak dotąd tablica z pociągami. Dotąd manewry na liście nie reagowały na dotknięcie
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("#stepList .slL>div.x{cursor:pointer}","#stepList .slL>div.x,#stepList .slL>div.pv{cursor:pointer}")
rep("function ovAuto(){ovwDue=performance.now()+16000}","""function ovAuto(){ovwDue=performance.now()+16000}
function ptFly(lat,lon){   // Wersja 366: podgląd miejsca na trasie (z listy „Przed nami”) – lot jak do widoku całej trasy; powrót sam po 16 s albo przyciskiem
  if(!vec||!vf||!route||window.browse||window.preview||demo)return false;
  const now=performance.now(),cam=vecCam(now);if(!cam)return false;
  const W=vpW(),H=vpH(),s1=clampS(Math.min(W-150,H*.5)/220);   // ok. 220 m na krótszym boku wolnego pola
  let top=Math.max(uiTopLim||0,100),bot=H-110;try{const b=$('bar').getBoundingClientRect();if(b.height>0&&b.top>H*.5)bot=b.top}catch(e){}
  const yc=(top+bot)/2,still=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const tl=lat-(H*.68-yc)/s1/111195,tn=lon;   // punkt na środku wolnego pola (kotwica kamery na 68% wysokości)
  if(ovTilt==null)ovTilt=tiltDeg;
  glideStop();ovwOff();
  if(!freeCam){freeCam=true;tgtRot=curRot;camHold()}
  const Wp=camW(),s0=scaleCur,d=dist(cam.lat,cam.lon,tl,tn),dr=angD(curRot,0),q0=tiltE(),vw=vwnPath(d,Wp/s0,Wp/s1);
  panGlide={fly:true,keep:true,auto:true,k:0,f:0,tp:now,t0:now,dur:still?1:Math.min(1500,Math.max(650,vw.S*500)),vw,W:{lat:tl,lon:tn},e0:panE,n0:panN,r0:curRot,dr,r1:0,s1,q0,q1:0,cy0:cyCur,cy1:.68};
  tiltOv=q0;tiltGo=null;updRecenter();return true;
}""")
rep("    r.append(I,T,D);L.append(r);slRows.push({r,D,al:it.al,i:it.k==='m'?it.i:null,xr,jr,ar,end});",
    """    if(!r.onclick&&route&&route.len>0){const q=routeAt(route,Math.min(route.len,Math.max(0,it.al)));r.classList.add('pv');r.setAttribute('role','button');r.tabIndex=0;   // Wersja 366: podgląd miejsca na mapie
      r.onclick=()=>{stepListClose();try{ptFly(q[0],q[1])}catch(e){}};r.onkeydown=e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();r.onclick()}}}
    r.append(I,T,D);L.append(r);slRows.push({r,D,al:it.al,i:it.k==='m'?it.i:null,xr,jr,ar,end});""")
rep('<span id="ver">wersja 365<','<span id="ver">wersja 366<')
open(dst,'w').write(s);print('zapisano',dst)
