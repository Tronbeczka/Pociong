# Wersja 243: dalsza mapa także przy oddaleniu i w 3D+ – góra ekranu zawsze pokazuje mapę (zgłoszenie: „Góra mapy dalej jest zablokowana,
# całość mapy powinna być widoczna” – zdjęcia lotnicze, bez trasy, postój, 3D, mapa oddalona: górne ok. 22% ekranu zajmowało niebo).
# 1) Dalsza mapa działała tylko przy skali od 0,3 px/m – przy oddaleniu była wyłączona, a nad brzegiem szczegółowej mapy było niebo. Teraz działa przy każdej skali.
#    Na rysowanej mapie ma własne tło (z-12 … z-5, zależnie od oddalenia) – nie zabiera tła szczegółowej mapie.
# 2) W 3D+ (64°) dalsza mapa sięga dalej (×7 zamiast ×4, nieco gęstsze płótno) – bez trasy (bez górnego paska) jej brzeg wypadał tuż przy górnej krawędzi.
# 3) Na zdjęciach lotniczych szczegółowe płótno zawsze wysunięte przed auto (dotąd przy oddaleniu cofało się do środka, bo sięgały tam dane rysowanej mapy –
#    zdjęć to nie dotyczy): dalej przed autem ostrzejsze zdjęcia.
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
# 3) szczegółowe płótno na zdjęciach – zawsze wysunięte
rep("""  if(vecData&&cam)d=Math.max(0,Math.min(d,vDataAhead(vecData,cam,b)*1.05*s-S/2));   // dalej, niż sięgają wczytane kafelki, nie ma czego rysować – wtedy płótno zostaje wyśrodkowane""",
"""  if(vecData&&cam&&!(ortoOn&&ortoFull))d=Math.max(0,Math.min(d,vDataAhead(vecData,cam,b)*1.05*s-S/2));   // dalej, niż sięgają wczytane kafelki, nie ma czego rysować – wtedy płótno zostaje wyśrodkowane (Wersja 243: na zdjęciach lotniczych bez tego ograniczenia – zdjęcia są wszędzie)""")
# 2) zasięg dalszej mapy zależny od nachylenia
rep("""const FAR_F=4;
var farCtx=null,farQ=1,vdFar=null,farT=0,farOn=false,farMissT=0,farNeed=true;
const farQw=()=>Math.min(1.5,window.devicePixelRatio||1,Math.max(1,vq));   // gęstość dalszego płótna (px płótna na px CSS): najwyżej 1,5 – w perspektywie i tak jest mocno zmniejszone""",
"""const farF=()=>tiltDeg>=60?7:4;   // Wersja 243: ile razy dalsza mapa jest większa od szczegółowej – w 3D+ (64°) do górnej krawędzi trzeba sięgnąć ok. 6× dalej niż w 3D
var farCtx=null,farQ=1,vdFar=null,farT=0,farOn=false,farMissT=0,farNeed=true;
const farQw=()=>Math.min(farF()>4?1.75:1.5,window.devicePixelRatio||1,Math.max(1,vq));   // gęstość dalszego płótna (px płótna na px CSS): 1,5 (3D) / 1,75 (3D+) – w perspektywie i tak jest mocno zmniejszone""")
rep("""function farShift(S){   // środek dalszego płótna względem kamery [px ekranu: wschód, północ] – w stronę „góry ekranu”, tylny brzeg ok. 0,2 boku płótna za autem
  const b=rad(-rotV()),d=FAR_F*S/2-Math.max(260,S*.2);""","""function farShift(S,F){   // środek dalszego płótna względem kamery [px ekranu: wschód, północ] – w stronę „góry ekranu”, tylny brzeg ok. 0,2 boku płótna za autem
  const b=rad(-rotV()),d=(F||farF())*S/2-Math.max(260,S*.2);""")
# farOrto: okno ostrzejszych kafelków liczone od bieżącego F
rep("""function farOrto(c,cam,sF,S,kx,cpx,cpy){""","""function farOrto(c,cam,sF,S,kx,cpx,cpy,F){""")
rep("""    const zf=z+1,nf=2**zf,bh=rad(-rotV()),gx=cpx+Math.sin(bh)*S*.95/FAR_F,gy=cpy-Math.cos(bh)*S*.95/FAR_F,hh=S*.62/FAR_F;""",
"""    const zf=z+1,nf=2**zf,bh=rad(-rotV()),gx=cpx+Math.sin(bh)*S*.95/F,gy=cpy-Math.cos(bh)*S*.95/F,hh=S*.62/F;""")
# 1) rysowana mapa: własne tło dalszej mapy (wideF)
rep("""  if(wideD&&wideD.P)set(wideD.P,wideD.lat,wideD.lon,null);
  if(vecData&&vecData.P)set(vecData.P,vecData.lat,vecData.lon,wideD?vecData.bb:null);
}""","""  const WF=wideF||wideD;   // Wersja 243: własne tło dalszej mapy (poziom wg jej skali); do czasu wczytania – tło szczegółowej mapy, jeśli jest
  if(WF&&WF.P)set(WF.P,WF.lat,WF.lon,null);
  if(vecData&&vecData.P)set(vecData.P,vecData.lat,vecData.lon,WF?vecData.bb:null);
}
// Wersja 243: tło dalszej mapy (rysowana mapa) – osobne od tła szczegółowej (wideD): jego poziom zależy od skali dalszej mapy, więc przy oddaleniu
// nie podmienia szczegółowej mapie tła na uboższe. Te same kafelki co loadWide (3×3 wokół środka dalszej mapy); gdy poziom i kafelek są te same – wspólne dane.
var wideF=null,wideFBusy=false,wideFFail=0;
async function loadWideF(cam,sc){
  if(wideFBusy||!cam||!(sc>0)||Date.now()<wideFFail)return;
  const z=sc<.0007?5:sc<.0028?6:sc<.012?8:sc<.06?10:12,n=Math.pow(2,z),fx=(cam.lon+180)/360*n,fy=(1-Math.log(Math.tan(rad(cam.lat))+1/Math.cos(rad(cam.lat)))/Math.PI)/2*n,tx=Math.floor(fx),ty=Math.floor(fy);
  const W0=wideF;if(W0&&W0.z===z&&W0.tx===tx&&W0.ty===ty)return;
  if(wideD&&wideD.z===z&&wideD.tx===tx&&wideD.ty===ty){wideF=wideD;return}
  wideFBusy=true;
  try{
    const tpl=await ofmUrl(),jobs=[];
    for(let dy=-1;dy<=1;dy++)for(let dx=-1;dx<=1;dx++)jobs.push(getTile(tpl,z,tx+dx,ty+dy));
    const t=(await Promise.allSettled(jobs)).filter(q=>q.status==='fulfilled').map(q=>q.value);
    if(t.length){const o=await buildMvtAsync(t,cam.lat,cam.lon,true);o.z=z;o.tx=tx;o.ty=ty;wideF=o}
    else wideFFail=Date.now()+8000;
  }catch(e){wideFFail=Date.now()+8000}
  wideFBusy=false;
}""")
rep("""function paintFar(cam,S){   // cam – środek dalszego płótna
  const c=farCtx,s=scaleCur,sF=s/FAR_F,""","""function paintFar(cam,S){   // cam – środek dalszego płótna
  const F=farF(),c=farCtx,s=scaleCur,sF=s/F,""")
rep("""  if(orto){const sh=farShift(S),r=farOrto(c,cam,sF,S,kx,S/2-sh[0]/FAR_F,S/2+sh[1]/FAR_F);keys=r.keys;miss=r.miss;z=r.z}""",
"""  if(orto){const sh=farShift(S,F),r=farOrto(c,cam,sF,S,kx,S/2-sh[0]/F,S/2+sh[1]/F,F);keys=r.keys;miss=r.miss;z=r.z}""")
rep("""  vdFar={cam,s:sF,kx,night,rot:rotV(),orto,data:vecData,wide:wideD,dmk:dmK,keys,miss,z};""","""  vdFar={cam,s:sF,F,kx,night,rot:rotV(),orto,data:vecData,wide:wideF||wideD,dmk:dmK,keys,miss,z};""")
rep("""  const on=!!(vec&&vd&&tiltDeg>8&&tiltE()>12&&scaleCur>=.3&&!window.__noFar);   // w 2D i przy dużym oddaleniu szczegółowa mapa wystarcza""",
"""  const on=!!(vec&&vd&&tiltDeg>8&&tiltE()>12&&!window.__noFar);   // w 2D szczegółowa mapa wystarcza (Wersja 243: także przy oddaleniu – dotąd poniżej 0,3 px/m było niebo)""")
rep("""  const sh=farShift(S),orto=!!(ortoOn&&ortoFull);
  if(!orto&&now>farMissT){farMissT=now+3000;try{loadWide({lat:cam.lat+sh[1]/scaleCur/111195,lon:cam.lon+sh[0]/scaleCur/vf.kx},.29)}catch(e){}}   // rysowana: tło z-12 wokół dalszej mapy (drogi główne, tereny, wody)
  let need=!vdFar||vdFar.night!==night||vdFar.orto!==orto||(!orto&&(vdFar.data!==vecData||vdFar.wide!==wideD||vdFar.dmk!==dmK));
  if(!need){
    const ex=(cam.lon-vdFar.cam.lon)*vdFar.kx*scaleCur,ey=(cam.lat-vdFar.cam.lat)*111195*scaleCur,k=scaleCur/(vdFar.s*FAR_F),dr=Math.abs(((rotV()-vdFar.rot)%360+540)%360-180);
    if(Math.hypot(ex+sh[0],ey+sh[1])>S*FAR_F*.1||k<.75||k>1.4||dr>15)need=true;""",
"""  const F=farF(),sh=farShift(S,F),orto=!!(ortoOn&&ortoFull);
  if(!orto&&now>farMissT){farMissT=now+3000;try{loadWideF({lat:cam.lat+sh[1]/scaleCur/111195,lon:cam.lon+sh[0]/scaleCur/vf.kx},Math.min(.29,scaleCur/F))}catch(e){}}   // rysowana: własne tło dalszej mapy (z-12 przy jeździe, przy oddaleniu niżej)
  let need=!vdFar||vdFar.F!==F||vdFar.night!==night||vdFar.orto!==orto||(!orto&&(vdFar.data!==vecData||vdFar.wide!==(wideF||wideD)||vdFar.dmk!==dmK));
  if(!need){
    const ex=(cam.lon-vdFar.cam.lon)*vdFar.kx*scaleCur,ey=(cam.lat-vdFar.cam.lat)*111195*scaleCur,k=scaleCur/(vdFar.s*F),dr=Math.abs(((rotV()-vdFar.rot)%360+540)%360-180);
    if(Math.hypot(ex+sh[0],ey+sh[1])>S*F*.1||k<.75||k>1.4||dr>15)need=true;""")
rep("// Pod nim leży drugie płótno (#vfar): obszar ×FAR_F w każdą stronę, w mniejszej rozdzielczości, wysunięte przed auto (tylny brzeg tuż za autem).",
"// Pod nim leży drugie płótno (#vfar): obszar ×4 (w 3D+ ×7) w każdą stronę, w mniejszej rozdzielczości, wysunięte przed auto (tylny brzeg tuż za autem).")
# 4) perspektywa zależna od ekranu: na ekranach wyższych niż 812 px (dłuższy bok) proporcjonalnie dalsza – ten sam obraz 3D co na 812 px.
#    Dotąd przy stałych 900 px na wysokich telefonach (844–956 px) w 3D+ horyzont płaszczyzny mapy wypadał tuż nad górną krawędzią albo na ekranie,
#    więc żadna mapa skończonej wielkości nie sięgała do góry ekranu.
rep("""// Co klatkę liczymy z geometrii (te same wzory co w CSS: perspective 900 px, rotateX, rotate), gdzie ten brzeg jest widoczny na ekranie, i dokładnie tam mgła osiąga pełne krycie – brzegu mapy nigdy nie widać.
var skyY=-1,""","""// Co klatkę liczymy z geometrii (te same wzory co w CSS: perspective PERSP px, rotateX, rotate), gdzie ten brzeg jest widoczny na ekranie, i dokładnie tam mgła osiąga pełne krycie – brzegu mapy nigdy nie widać.
// Wersja 243: odległość perspektywy (PERSP) zależy od ekranu: 900 px do 812 px dłuższego boku, powyżej – proporcjonalnie więcej (ten sam obraz 3D co na 812 px).
// Przy stałych 900 px na wyższych telefonach (844–956 px) w 3D+ horyzont płaszczyzny mapy wypadał tuż nad górną krawędzią ekranu albo na nim – żadna mapa nie sięgała do góry.
var PERSP=900;
function perspUpd(){const v=Math.max(window.innerWidth||0,window.innerHeight||0),p=Math.round(900*Math.max(1,v/812)),e=$('view');PERSP=p;if(e&&e.style.perspective!==p+'px')e.style.perspective=p+'px'}
var skyY=-1,""")
rep("""H=window.innerHeight,P=900,th=rad(tiltE())""","""H=window.innerHeight,P=PERSP,th=rad(tiltE())""",2)
rep("""  if(z>=850)return null;
  const k=900/(900-z);""","""  if(z>=PERSP-50)return null;
  const k=PERSP/(PERSP-z);""")
rep("""if(z>=850)return null;const k=900/(900-z);return {x:Px""","""if(z>=PERSP-50)return null;const k=PERSP/(PERSP-z);return {x:Px""")
rep("""window.addEventListener('resize',()=>{sizeMk();if(typeof sizeV==='function')sizeV()});sizeMk();""",
"""window.addEventListener('resize',()=>{sizeMk();perspUpd();if(typeof sizeV==='function')sizeV()});sizeMk();perspUpd();""")
# 5) wielkość dalszej mapy wyliczana z nachylenia i ekranu (zamiast stałych 4 / 7) + przemalowanie, gdy jej brzeg dochodzi do górnej krawędzi
rep("""const farF=()=>tiltDeg>=60?7:4;   // Wersja 243: ile razy dalsza mapa jest większa od szczegółowej – w 3D+ (64°) do górnej krawędzi trzeba sięgnąć ok. 6× dalej niż w 3D
var farCtx=null,""","""// Wersja 243: ile razy dalsza mapa jest większa od szczegółowej – tyle, ile trzeba przy obecnym nachyleniu i ekranie (3D: 4, widok kierowcy do ok. 4,75, 3D+ ok. 7,25)
const FAR_MAX=7.5;
var farFc=4,farEh=NaN;   // farEh: daleki brzeg dalszej mapy na ekranie (y od góry, z poprzedniej klatki)
const farF=()=>farFc;
function farFneed(S){   // brzeg dalszej mapy ma leżeć 12 px nad ekranem także po oddaleniu o 18% albo przejechaniu kawałka (przemalowanie jest rzadkie)
  const H=window.innerHeight,P=PERSP,th=rad(tiltE()),sn=Math.sin(th),cs=Math.cos(th),A=-.45*H-12,Y0=(cyCur-.45)*H,den=P*cs+A*sn;
  if(!(den>1))return FAR_MAX;   // horyzont na ekranie (nie przy PERSP wg ekranu) – tyle, ile się da
  return Math.max(4,Math.min(FAR_MAX,(P*(Y0-A)/den/.82+Math.max(260,S*.2))/S));   // P(Y0−A)/den – potrzebny zasięg przed kamerą [px płaszczyzny]; z tyłu zostaje max(260, 0,2·S)
}
var farCtx=null,""")
rep("""const farQw=()=>Math.min(farF()>4?1.75:1.5,""","""const farQw=()=>Math.min(farF()>5?1.75:1.5,""")
rep("""// Pod nim leży drugie płótno (#vfar): obszar ×4 (w 3D+ ×7) w każdą stronę,""","""// Pod nim leży drugie płótno (#vfar): obszar ×4–7,5 (wg nachylenia) w każdą stronę,""")
rep("""  const eh=F?skyEdge(F.tx,F.ty,F.k,S):e,hz=""","""  const eh=F?skyEdge(F.tx,F.ty,F.k,S):e;farEh=F?eh:NaN;const hz=""")
rep("""  const rZ=drawVec.sp?scaleCur/drawVec.sp:1,zo=rZ<.995;drawVec.sp=scaleCur;""","""  const rZ=drawVec.sp?scaleCur/drawVec.sp:1,zo=rZ<.995;drawVec.sp=scaleCur;drawVec.zo=zo?rZ:0;   // zo – także dla dalszej mapy (Wersja 243)""")
rep("""function paintFar(cam,S){   // cam – środek dalszego płótna
  const F=farF(),c=farCtx,s=scaleCur,sF=s/F,""","""function paintFar(cam,S,sP){   // cam – środek dalszego płótna; sP – skala malowania (przy oddalaniu mniejsza od bieżącej: mapa z wyprzedzeniem)
  const F=farF(),c=farCtx,s=sP||scaleCur,sF=s/F,""")
rep("""  if(orto){const sh=farShift(S,F),r=farOrto(c,cam,sF,S,kx,S/2-sh[0]/F,S/2+sh[1]/F,F);""","""  if(orto){const sh=farShift(S,F),q=s/scaleCur,r=farOrto(c,cam,sF,S,kx,S/2-sh[0]*q/F,S/2+sh[1]*q/F,F/q);""")
rep("""  if(!farCtx||el.width!==Math.round(S*farQw()))sizeFar();
  if(!farCtx)return null;
  const F=farF(),sh=farShift(S,F),orto=!!(ortoOn&&ortoFull);""","""  {const Fn=Math.ceil(farFneed(S)*4)/4;if(Fn>farFc||Fn<farFc-.5)farFc=Fn}   // Wersja 243: większa – od razu; mniejsza – dopiero przy wyraźnej różnicy (bez przemalowań przy każdej zmianie nachylenia)
  if(!farCtx||el.width!==Math.round(S*farQw()))sizeFar();
  if(!farCtx)return null;
  const F=farF(),sh=farShift(S,F),orto=!!(ortoOn&&ortoFull),zo=drawVec.zo||0;   // zo: oddalanie w tej klatce (stosunek skal) albo 0
  let urg=false;""")
rep("""    if(Math.hypot(ex+sh[0],ey+sh[1])>S*F*.1||k<.75||k>1.4||dr>15)need=true;   // dalsza mapa sięga z dużym zapasem (do ok. 3,8 boku szczegółowej) – przemalowanie rzadko""",
"""    if(Math.hypot(ex+sh[0],ey+sh[1])>S*F*.1||k<.75||k>(zo?1.8:1.4)||dr>15)need=true;   // dalsza mapa sięga z zapasem (brzeg ok. 20 px nad ekranem) – przemalowanie rzadko
    else if(farEh>-4&&!(skyEdge(sh[0],-sh[1],F,S)>farEh-8)){need=true;urg=true}   // Wersja 243: brzeg dalszej mapy doszedł do górnej krawędzi, a świeżo namalowana sięgnie wyżej – przemalowanie od razu""")
rep("""  if(need&&now-farT>(vdFar?450:0)&&now-lastVt>30){paintFar({lat:cam.lat+sh[1]/scaleCur/111195,lon:cam.lon+sh[0]/scaleCur/vf.kx},S);farT=now}""",
"""  if(need&&now-farT>(vdFar?(urg?120:450):0)&&now-lastVt>30){paintFar({lat:cam.lat+sh[1]/scaleCur/111195,lon:cam.lon+sh[0]/scaleCur/vf.kx},S,zo?scaleCur*Math.max(.7,Math.pow(zo,6)):scaleCur);farT=now}   // przy oddalaniu – z wyprzedzeniem, jak szczegółowa""")
rep('<span id="ver">wersja 242<','<span id="ver">wersja 243<')
open(dst,'w').write(s);print('zapisano',dst)
