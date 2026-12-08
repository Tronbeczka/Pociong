# Wersja 217: powiększenie skrzyżowania – większe okienko, wcześniej na szybkich drogach, z liniami pasów, strzałkami i trasą na właściwym pasie
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:90]);s=s.replace(a,b)
rep("#jp{position:absolute;left:10px;top:calc(env(safe-area-inset-top,0px) + 215px);width:120px;height:120px;",
    "#jp{position:absolute;left:10px;top:calc(env(safe-area-inset-top,0px) + 215px);width:168px;height:168px;")
rep('<canvas id="jp" width="240" height="240" style="display:none">','<canvas id="jp" width="336" height="336" style="display:none">')
i0=s.index("// mały podgląd skrzyżowania z góry (kierunek przejazdu u góry)")
i1=s.index("// motywy, sygnały, przyciemnienie nocne",i0)
old=s[i0:i1];assert old.count('function drawJunction()')==1 and len(old)<4000
NEW=r"""// mały podgląd skrzyżowania z góry (kierunek przejazdu u góry)
// Wersja 217: okienko większe (168 px zamiast 120), na szybszej drodze pojawia się wcześniej (ok. 11 s jazdy przed manewrem, od 130 do 450 m – dotąd zawsze
// od 130 m), drogi mają szerokość jak na mapie z bliska, a na nich linie pasów i strzałki (te same co na jezdni, wersja 206); trasa i auto jadą pasem
// wybranym do manewru (wersja 216). Bez danych o pasach – jak dotąd: trasa na prawej połowie jezdni.
let jpAt=0;
const JP={S:336,cx:168,cy:200,k:2.8};   // płótno 336×336 (okienko 168 px), środek skrzyżowania, skala [px płótna / m] – ok. 120 m w poprzek (strzałki pasów mieszczą się na wlocie)
function drawJunction(){
  const cv=$('jp');
  const st=route&&route.steps&&nav&&nav.i>0?route.steps[nav.i]:null,sp=(gpsOk&&gpsOk.speed)||0,dOn=Math.max(130,Math.min(450,sp*11));
  const on=vec&&st&&['turn','fork','roundabout','rotary','off ramp','on ramp','end of road','merge'].includes(st.type)&&nav.d<(cv.style.display==='block'?dOn+40:dOn)&&nav.d>4&&!freeCam&&!ecoOn;
  if(!on){if(cv.style.display!=='none')cv.style.display='none';return}
  const now=performance.now();if(now-jpAt<140)return;jpAt=now;
  cv.style.display='block';
  const D=vecData&&vecData.P?vecData:null,P=D?D.P:{},c=cv.getContext('2d'),at=route.along+nav.d,K=JP.k;   // bez wczytanej mapy: sama trasa na czystym tle
  const m=routeAt(route,at),a=routeAt(route,at-25),b=routeAt(route,at+25),O=D||{lat:m[0],lon:m[1]};
  const brg=rad(bear(a[0],a[1],m[0],m[1])),kx=111195*Math.cos(rad(O.lat)),mx_=(m[1]-O.lon)*kx,my=(m[0]-O.lat)*111195;
  const pal=themePal(PAL[night?'night':'day']);
  c.setTransform(1,0,0,1,0,0);c.fillStyle=pal.bg;c.fillRect(0,0,JP.S,JP.S);
  c.save();c.translate(JP.cx,JP.cy);c.rotate(-brg);c.scale(K,-K);c.translate(-mx_,-my);c.lineCap='round';c.lineJoin='round';
  const RW=k=>VC[k].m*2.4;   // szerokość jezdni jak na mapie z bliska – linie pasów dzielą właśnie tę szerokość
  for(const k of ['sv','rs','tr','sc','pr','mwl','mw'])if(P[k]){c.strokeStyle=pal.casing;c.lineWidth=RW(k)+2;c.stroke(P[k])}
  for(const k of ['sv','rs','tr','sc','pr','mwl','mw'])if(P[k]){c.strokeStyle=pal[k==='mwl'?'mw':k];c.lineWidth=RW(k);c.stroke(P[k])}
  if(D)try{const cam=vf&&vf.cam?vf.cam:{lat:m[0],lon:m[1]};llDraw(c,D,K,pal,night,true,0,cam);llDraw(c,D,K,pal,night,true,1,cam)}catch(e){lnFail(e)}   // linie pasów i strzałki
  // trasa (i auto) na pasie: przesunięcie z planu pasów, bez danych – prawa połowa jezdni; łagodnie (najwyżej 0,35 m na metr)
  const d0=Math.max(0,route.along-30),d1=Math.min(route.len,at+90),def=VC.tr.m*.6,ss=scaleCur||1,DS=[],OF=[];
  for(let d=d0;d<=d1+.1;d+=5){DS.push(d);const p=llOffPx(route,d);OF.push(p==null?def:p/ss)}
  for(let i=1;i<OF.length;i++){const lim=.35*(DS[i]-DS[i-1]);OF[i]=Math.max(OF[i-1]-lim,Math.min(OF[i-1]+lim,OF[i]))}
  for(let i=OF.length-2;i>=0;i--){const lim=.35*(DS[i+1]-DS[i]);OF[i]=Math.max(OF[i+1]-lim,Math.min(OF[i+1]+lim,OF[i]))}
  const at2=(d,o)=>{const q=routeAt(route,d),q0=routeAt(route,Math.max(0,d-3)),q1=routeAt(route,Math.min(route.len,d+3));let tx=(q1[1]-q0[1])*kx,ty=(q1[0]-q0[0])*111195;const L=Math.hypot(tx,ty)||1;tx/=L;ty/=L;
    return [(q[1]-O.lon)*kx+ty*o,(q[0]-O.lat)*111195-tx*o]};   // o – w prawo od kierunku jazdy [m]
  c.strokeStyle='#fff';c.lineWidth=11/K;c.beginPath();DS.forEach((d,i)=>{const p=at2(d,OF[i]);i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1])});c.stroke();   // jasna obwódka – trasa widoczna na liniach pasów
  c.strokeStyle='#1a73e8';c.lineWidth=7/K;c.stroke();
  const d=route.along||0,i=Math.max(0,Math.min(OF.length-1,Math.round((d-d0)/5))),p=at2(d,OF[i]),M=c.getTransform(),q=M.transformPoint(new DOMPoint(p[0],p[1]));
  c.restore();
  // auto: kropka na trasie, na swoim pasie; daleko przed skrzyżowaniem – przy dolnym brzegu okienka (jak dotąd)
  c.fillStyle='#1a73e8';c.strokeStyle='#fff';c.lineWidth=5;c.beginPath();c.arc(Math.max(16,Math.min(JP.S-16,q.x)),Math.min(JP.S-16,q.y),13,0,6.3);c.fill();c.stroke();
}
"""
s=s[:i0]+NEW+s[i1:]
rep('<span id="ver">wersja 216<','<span id="ver">wersja 217<')
open(dst,'w').write(s);print('zapisano',dst)
