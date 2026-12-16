# Wersja 259: ostry zakręt także bez trasy – na drodze, którą jedziemy (ślad drogi z mapy)
import asyncio,sys,os,math,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v259.html');VER=os.environ.get('VER','wersja 259')
OUT='/tmp/shots/v259';os.makedirs(OUT,exist_ok=True)
MK="""(a)=>{   // ślad drogi: na północ 900 m, łuk w prawo (promień a.R, 90°), na wschód 400 m – w metrach od środka danych mapy
  const D={lat:51.05,lon:16.9,spOk:true,SP:[]},kx=111195*Math.cos(51.05*Math.PI/180),pts=[[0,0]];let x=0,y=0,h=0;
  const go=L=>{for(let i=0;i<L/10;i++){x+=10*Math.sin(h*Math.PI/180);y+=10*Math.cos(h*Math.PI/180);pts.push([x,y])}};
  const arc=(R,a)=>{const st=a>0?5:-5;for(let i=0;i<Math.abs(a)/5;i++){const L=R*5*Math.PI/180,hh=h+st/2;x+=L*Math.sin(hh*Math.PI/180);y+=L*Math.cos(hh*Math.PI/180);h+=st;pts.push([x,y])}};
  go(900);arc(a.R,90);go(400);const cum=[0];for(let i=1;i<pts.length;i++)cum.push(cum[i-1]+Math.hypot(pts[i][0]-pts[i-1][0],pts[i][1]-pts[i-1][1]));
  window.__T0={D,kx,main:{pts,cum,len:cum[cum.length-1],end:'junction'},br:[],len:cum[cum.length-1]};
  window.__P=yy=>({lat:D.lat+yy/111195,lon:D.lon,speed:a.v,heading:0});return 1}"""
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.05,lon=16.9,app=APP,ls={'wxMap':'false'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate(MK,{'R':45,'v':25})
        r=await pg.evaluate("()=>{const c=curveAheadTrace(__T0,__P(600));return c&&{st:Math.round(c.st),d:Math.round(c.d),R:Math.round(c.R),ang:Math.round(c.ang),lat:c.lat}}")
        t('ślad drogi: łuk w prawo (promień ok. 45 m) od ok. 900 m, 300 m przed autem',r and 880<=r['st']<=940 and 280<=r['d']<=340 and 35<=r['R']<=60 and r['ang']>=55,r)
        r=await pg.evaluate("()=>[curveAheadTrace(__T0,__P(300)),curveAheadTrace(__T0,{lat:__P(600).lat,lon:16.9+50/(111195*Math.cos(51.05*Math.PI/180)),speed:25,heading:0})]")
        t('łuk dalej niż ok. 520 m – jeszcze nie; auto 50 m obok śladu – nie',r==[None,None],r)
        r=await pg.evaluate("""()=>{const D=__T0.D;D.spOk=false;const a=curveAheadTrace(__T0,__P(600));D.spOk=true;
          D.SP=[{nm:'',ref:'',jn:1,p:__T0.main.pts.slice(85,110),v:50,vf:null,vb:null,ow:1}];const b=curveAheadTrace(__T0,__P(600));D.SP=[];return [a,b]}""")
        t('bez danych o drogach wokół – nie; łuk na rondzie (junction=roundabout/circular) – nie',r==[None,None],r)
        # bez trasy, 90 km/h: okienko i jedna zapowiedź; bliżej – bez drugiej
        q=await pg.evaluate("""()=>{route=null;limV=null;lastTrace=__T0;cvLast=null;window.__said=[];const o=say;say=function(k,t){window.__said.push(t);return o.apply(this,arguments)};
          const a=curveCheck(__P(720)),b=curveCheck(__P(780)),c=curveCheck(__P(850));return {a,b,c,said:window.__said.slice()}}""")
        t('bez trasy 90 km/h: „Za … m ostry zakręt w prawo” i jedna zapowiedź (bliżej – bez drugiej)',q['a'] and q['a']['txt'].endswith('ostry zakręt w prawo') and q['b'] and q['c'] and len([x for x in q['said'] if 'ostry zakręt' in x])==1,q)
        q=await pg.evaluate("()=>{cvLast=null;limV=null;return [curveCheck(Object.assign(__P(720),{speed:11})),curveCheck(Object.assign(__P(720),{speed:15}))]}")
        t('bez trasy: 40 i 54 km/h – bez ostrzeżenia (tylko od 60 km/h)',q==[None,None],q)
        q=await pg.evaluate("()=>{cvLast=null;limV=50;const a=curveCheck(__P(720));limV=null;cvLast=null;const b=curveCheck(__P(720));return [a,!!b]}")
        t('bez trasy przy ograniczeniu do 50 km/h (miasto) – bez ostrzeżenia; poza zabudową – tak',q==[None,True],q)
        r=await pg.evaluate("""()=>{const P=[];let x=0,y=0;for(let i=0;i<30;i++){y+=10;P.push([x,y])}for(let i=0;i<30;i++){x+=10*Math.sin(64*Math.PI/180);y+=10*Math.cos(64*Math.PI/180);P.push([x,y])}
          return curveFind(P,0,10,null)}""")
        t('załamanie w jednym punkcie (64°) – nie ostry łuk',r is None,r)
        await pg.evaluate(MK,{'R':400,'v':25})
        q=await pg.evaluate("()=>{lastTrace=__T0;cvLast=null;limV=null;return [curveAheadTrace(__T0,__P(600)),curveCheck(__P(750))]}")
        t('łagodny łuk (promień 400 m) – bez ostrzeżenia',q[1] is None and (q[0] is None or q[0]['R']>200),q)
        q=await pg.evaluate("""()=>{const sv=[route,curveAhead];route={sid:99,off:0};curveAhead=()=>({st:1000,en:1050,d:100,ang:60,R:50});limV=50;cvLast=null;
          const a=curveCheck({speed:20,lat:0,lon:0});curveAhead=()=>({st:1000,en:1050,d:100,ang:60,R:25});cvLast=null;const b=curveCheck({speed:20,lat:0,lon:0});
          limV=90;curveAhead=()=>({st:1000,en:1050,d:100,ang:60,R:50});cvLast=null;const c=curveCheck({speed:20,lat:0,lon:0});route=sv[0];curveAhead=sv[1];limV=null;cvLast=null;return [a,!!b,!!c]}""")
        t('na trasie w mieście (50 km/h): łuk o promieniu 50 m – nie, 25 m – tak; poza miastem 50 m – tak',q==[None,True,True],q)
        # w okienku znaku (pełna ścieżka signCheck) bez trasy
        await pg.evaluate(MK,{'R':45,'v':25})
        await goto(pg,51.05+700/111195,16.9,hd=0,speed=25,zoom=1,tilt=50,wait=600)
        q=await pg.evaluate("()=>{route=null;cvLast=null;limV=null;lastTrace=__T0;signCheck(__P(720));return {on:$('sig').classList.contains('on'),tx:$('sigt').textContent}}")
        t('okienko znaku: „Za 1x0 m ostry zakręt w prawo”',q['on'] and q['tx'].startswith('Za 1') and q['tx'].endswith('m ostry zakręt w prawo'),q)
        await pg.screenshot(path=f'{OUT}/t_free_curve.png')
        await b.close()
    t.end()
asyncio.run(main())
