# Wersja 259: ostry zakręt także bez trasy – na drodze, którą jedziemy (śledzenie drogi z mapy, to samo co przy przejazdach kolejowych): okienko ze znakiem
# i jedna zapowiedź, gdy jedziemy za szybko jak na łuk przed nami. Wspólne szukanie łuku dla trasy i dla śledzonej drogi (geometria w metrach).
import sys
src,dst=sys.argv[1],sys.argv[2]
s=open(src).read()
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:100]);s=s.replace(a,b)
rep("""var cvLast=null;
function curveAhead(){
  const R0=route;if(!R0||!R0.pts||R0.pts.length<3||!(R0.len>0)||R0.off>40)return null;
  const S=10,a0=R0.along+40,a1=Math.min(R0.len-20,R0.along+520);if(a1-a0<4*S)return null;
  const P=[];for(let a=a0;a<=a1;a+=S)P.push(routeAt(R0,a));
  const H=[];for(let k=0;k<P.length-1;k++)H.push(bear(P[k][0],P[k][1],P[k+1][0],P[k+1][1]));
  const D=[];for(let k=0;k<H.length-1;k++){let x=H[k+1]-H[k];x=((x+540)%360)-180;D.push(x)}
  for(let i=0;i<D.length;i++){
    let s=0;
    for(let j=i;j<Math.min(D.length,i+10);j++){
      s+=D[j];if(Math.abs(s)<55)continue;
      let b=i;while(b<j&&Math.abs(s-D[b])>=55&&(s-D[b])*s>0){s-=D[b];b++}   // bez prostego odcinka przed łukiem: najkrótsze okno (promień i początek łuku dokładniej)
      const L=(j-b+1)*S,st=a0+(b+1)*S-S/2,en=a0+(j+1)*S;
      if(R0.steps&&R0.steps.some(q=>q.off>st-70&&q.off<en+40&&q.type!=='depart'&&q.type!=='new name'&&!(q.type==='continue'&&(!q.mod||q.mod==='straight'))))return null;   // łuk przy manewrze
      return {st,en,d:st-R0.along,ang:s,R:L/(Math.abs(s)*Math.PI/180)};
    }
  }
  return null;
}""","""var cvLast=null;
// Wersja 259: szukanie łuku wspólne dla trasy i śledzonej drogi: P – punkty co S m od a0 (w metrach: [x na wschód, y na północ]); skip(st,en) – łuk do pominięcia
function curveFind(P,a0,S,skip){
  const H=[];for(let k=0;k<P.length-1;k++)H.push(Math.atan2(P[k+1][0]-P[k][0],P[k+1][1]-P[k][1])*180/Math.PI);
  const D=[];for(let k=0;k<H.length-1;k++){let x=H[k+1]-H[k];x=((x+540)%360)-180;D.push(x)}
  for(let i=0;i<D.length;i++){
    let s=0;
    for(let j=i;j<Math.min(D.length,i+10);j++){
      s+=D[j];if(Math.abs(s)<55)continue;
      let b=i;while(b<j&&Math.abs(s-D[b])>=55&&(s-D[b])*s>0){s-=D[b];b++}   // bez prostego odcinka przed łukiem: najkrótsze okno (promień i początek łuku dokładniej)
      if(j-b<2)break;   // załamanie w jednym punkcie (rzadko narysowany łuk w danych mapy, ok. 10–20 m) – nie wiemy, jak ostry jest naprawdę; szukamy dalej
      const L=(j-b+1)*S,st=a0+(b+1)*S-S/2,en=a0+(j+1)*S;
      if(skip&&skip(st,en))return null;
      return {st,en,ang:s,R:L/(Math.abs(s)*Math.PI/180)};
    }
  }
  return null;
}
function curveAhead(){
  const R0=route;if(!R0||!R0.pts||R0.pts.length<3||!(R0.len>0)||R0.off>40)return null;
  const S=10,a0=R0.along+40,a1=Math.min(R0.len-20,R0.along+520);if(a1-a0<4*S)return null;
  const P=[],o=routeAt(R0,a0),kx=111195*Math.cos(rad(o[0]));for(let a=a0;a<=a1;a+=S){const q=routeAt(R0,a);P.push([(q[1]-o[1])*kx,(q[0]-o[0])*111195])}
  const c=curveFind(P,a0,S,(st,en)=>!!(R0.steps&&R0.steps.some(q=>(q.off>st-70&&q.off<en+40&&q.type!=='depart'&&q.type!=='new name'&&!(q.type==='continue'&&(!q.mod||q.mod==='straight')))||
    (/^(roundabout|rotary|roundabout turn|exit roundabout)$/.test(q.type)&&st>q.off-70&&st<q.off+350))));   // łuk przy manewrze; na rondzie – także wyjazd z dużego ronda (do 350 m od wjazdu)
  if(!c)return null;
  {const D=vecData;if(D&&D.SP&&D.SP.length){const q=routeAt(R0,(c.st+c.en)/2),kx=111195*Math.cos(rad(D.lat)),m=spMatch(D,(q[1]-D.lon)*kx,(q[0]-D.lat)*111195,null,12);if(m&&m.w.jn)return null}}   // łuk ronda, którego trasa nie opisuje jako ronda
  c.d=c.st-R0.along;return c;
}
// Wersja 259: bez trasy – łuk na śledzonej drodze (lastTrace: droga przed autem z mapy, do 1,5 km; kończy się na skrzyżowaniu, na którym trzeba skręcić, i przed rondem)
function curveAheadTrace(T,p){
  if(!T||!T.main||!T.main.pts||T.main.pts.length<2||!(T.main.len>=80)||!T.D||!T.D.spOk)return null;   // bez danych o drogach wokół (ograniczenia, ronda) – nie ostrzegamy
  const M=T.main,Q=M.pts,cum=M.cum,x=(p.lon-T.D.lon)*T.kx,y=(p.lat-T.D.lat)*111195;
  let ca=0,bd=1e9;   // auto na śladzie (ślad bywa z poprzedniego odczytu)
  for(let i=1;i<Q.length;i++){const ax=Q[i-1][0],ay=Q[i-1][1],dx=Q[i][0]-ax,dy=Q[i][1]-ay,L2=dx*dx+dy*dy||1e-9;let t=((x-ax)*dx+(y-ay)*dy)/L2;t=t<0?0:t>1?1:t;const d=Math.hypot(ax+dx*t-x,ay+dy*t-y);if(d<bd){bd=d;ca=cum[i-1]+Math.sqrt(L2)*t}}
  if(bd>30)return null;
  const at=a=>{let i=1;while(i<cum.length-1&&cum[i]<a)i++;const L=cum[i]-cum[i-1],t=L>0?Math.max(0,Math.min(1,(a-cum[i-1])/L)):0;return [Q[i-1][0]+(Q[i][0]-Q[i-1][0])*t,Q[i-1][1]+(Q[i][1]-Q[i-1][1])*t]};
  const S=10,a0=ca+40,a1=Math.min(M.len-10,ca+520);if(a1-a0<4*S)return null;
  const P=[];for(let a=a0;a<=a1;a+=S)P.push(at(a));
  const c=curveFind(P,a0,S,null);if(!c)return null;
  const g=at(c.st),h=at(c.en);c.d=c.st-ca;c.lat=T.D.lat+g[1]/111195;c.lon=T.D.lon+g[0]/T.kx;c.lat2=T.D.lat+h[1]/111195;c.lon2=T.D.lon+h[0]/T.kx;return c;
}""")
rep("""function curveCheck(p){   // {d, txt, ic} – okienko o zakręcie, gdy trzeba zwolnić
  const v=p.speed||0;if(!route||window.preview||v*3.6<45)return null;
  const c=curveAhead();if(!c)return null;
  const vs=Math.sqrt(2.6*c.R);if(v<vs+12/3.6)return null;
  if(c.d<25||c.d>Math.max(150,v*10))return null;
  const R=c.ang>0,dd=Math.max(10,Math.round(c.d/10)*10),sid=route.sid;
  if(!(cvLast&&cvLast.sid===sid&&c.st<=cvLast.en+30)){   // nowy łuk (ten sam łuk widziany dalej – bez drugiej zapowiedzi)
    cvLast={st:c.st,en:c.en,sid};
    say('cv'+Math.round(c.st/50)+'.'+sid,""","""function curveCheck(p){   // {d, txt, ic} – okienko o zakręcie, gdy trzeba zwolnić
  const v=p.speed||0;if(window.preview||v*3.6<45)return null;
  const tr=!route||route.off>=100;   // Wersja 259: bez trasy albo daleko od niej – droga, którą jedziemy
  if(tr&&(v*3.6<60||(limV!=null&&limV<=50)))return null;   // bez trasy tylko poza zabudową (przy ograniczeniu do 50 km/h w mieście – nie: ślad drogi nie wie, gdzie skręcimy)
  const c=tr?curveAheadTrace(lastTrace,p):curveAhead();if(!c)return null;
  const vs=Math.sqrt(2.6*c.R);if(v<vs+12/3.6)return null;
  if(c.d<25||c.d>Math.max(150,v*10))return null;
  if((limV!=null?limV<=50:!(tr||(vecData&&vecData.spOk)))&&c.R>=35)return null;   // w mieście (ograniczenie do 50 km/h) – a zanim dojdą dane o ograniczeniach, na wszelki wypadek – tylko naprawdę ciasne łuki
  const R=c.ang>0,dd=Math.max(10,Math.round(c.d/10)*10),sid=tr?'t':route.sid;
  const same=cvLast&&(tr?cvLast.sid==='t'&&Math.min(dist(c.lat,c.lon,cvLast.lat,cvLast.lon),dist(c.lat,c.lon,cvLast.lat2,cvLast.lon2))<80:cvLast.sid===sid&&c.st<=cvLast.en+30);
  if(!same){   // nowy łuk (ten sam łuk widziany dalej – bez drugiej zapowiedzi)
    cvLast=tr?{sid,lat:c.lat,lon:c.lon,lat2:c.lat2,lon2:c.lon2}:{st:c.st,en:c.en,sid};
    say('cv'+(tr?Math.round(c.lat*2000)+'.'+Math.round(c.lon*2000):Math.round(c.st/50))+'.'+sid,""")
rep("""  }else cvLast.en=Math.max(cvLast.en,c.en);
  return {d:c.d,txt:'Za '+dd+' m ostry zakręt w '+(R?'prawo':'lewo'),ic:R?'curve_R':'curve_L'};""","""  }else if(tr){cvLast.lat2=c.lat2;cvLast.lon2=c.lon2}else cvLast.en=Math.max(cvLast.en,c.en);
  return {d:c.d,txt:'Za '+dd+' m ostry zakręt w '+(R?'prawo':'lewo'),ic:R?'curve_R':'curve_L'};""")
# rondo (junction=roundabout/circular w danych o drogach wokół auta) – duże ronda nie są rozpoznawane w śladzie drogi jako pętla, a ich łuk to nie „ostry zakręt”
rep("""  return {nm:t.name||'',ref:t.ref||'',p:pts,v:mv,""","""  return {nm:t.name||'',ref:t.ref||'',jn:(t.junction==='roundabout'||t.junction==='circular')?1:0,p:pts,v:mv,""")
rep("""  const c=curveFind(P,a0,S,null);if(!c)return null;
  const g=at(c.st),h=at(c.en);""","""  const c=curveFind(P,a0,S,null);if(!c)return null;
  if(T.D.SP&&T.D.SP.length){const q=at((c.st+c.en)/2),m=spMatch(T.D,q[0],q[1],null,12);if(m&&m.w.jn)return null}   // łuk ronda
  const g=at(c.st),h=at(c.en);""")
rep('<span id="ver">wersja 258<','<span id="ver">wersja 259<')
open(dst,'w').write(s);print('zapisano',dst)
