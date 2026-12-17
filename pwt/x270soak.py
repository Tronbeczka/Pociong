# szerszy przegląd błędów JS: free – jazda bez trasy (z przerwami GPS i aplikacją w tle), off – zjazd z trasy i nowa trasa,
# rot – jazda z trasą i obracaniem ekranu (pion ↔ poziom); po drodze otwieranie paneli. Wypisuje wszystkie błędy z miejscem.
import asyncio,sys,os,time
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];MODE=sys.argv[2] if len(sys.argv)>2 else 'free'
NIGHT=len(sys.argv)>3 and sys.argv[3]=='night'
DST=(51.0300,16.7700)
FEED="""(a)=>{try{dr=null;drOn=false}catch(e){}const T0=Math.max(window.__T||0,Date.now(),(last&&last.t)||0);let k=0;
  for(const q of a.pts){k++;window.__T=T0+k*a.dt;onPos({coords:{latitude:q[0],longitude:q[1],speed:a.v,heading:q[2],accuracy:5},timestamp:window.__T})}}"""
PTS="(a)=>{const out=[];for(let s=a.from;s<=a.to+.1;s+=a.step){const p=routeAt(route,s),q=routeAt(route,Math.min(route.len,s+6)),r=routeAt(route,Math.max(0,s-6));out.push([p[0],p[1],bear(r[0],r[1],q[0],q[1])])}return out}"
ACTS=[
 ("lista","()=>{$('banner').click()}","()=>{stepListClose()}"),
 ("szukaj","()=>{$('srchfab').click()}","()=>{pdClose()}"),
 ("ustawienia","()=>{$('setfab').click()}","()=>{$('setBack').click()}"),
 ("3D","()=>{$('tilt').click()}","()=>{$('tilt').click()}"),
 ("HUD","()=>{$('hudBtn').click()}","()=>{$('hudX').click()}"),
 ("noc","()=>{$('night').click()}","()=>{$('night').click()}"),
 ("tablica","()=>{const x=(typeof xAll!=='undefined'&&xAll&&xAll[0])||(route&&route.xs||[])[0];if(x)showBoard(x)}","()=>{$('xBoard').style.display='none'}"),
 ("kompas","()=>{$('compass').click()}","()=>{}"),
 ("zgłoś","()=>{$('repfab').click()}","()=>{try{$('repSheet').style.display='none'}catch(e){}}"),
 ("w tle","()=>{Object.defineProperty(document,'hidden',{value:true,configurable:true});document.dispatchEvent(new Event('visibilitychange'))}",
          "()=>{Object.defineProperty(document,'hidden',{value:false,configurable:true});document.dispatchEvent(new Event('visibilitychange'))}"),
]
async def act(pg,k,logs):
    nm,o,c=ACTS[k%len(ACTS)]
    try:
        await pg.evaluate(o);await pg.wait_for_timeout(600);await pg.evaluate(c);await pg.wait_for_timeout(200)
    except Exception as e:logs.append('test: '+nm+': '+str(e)[:200])
async def gap(pg):   # przerwa GPS: czekamy, aż zegar strony dogoni znaczniki czasu i minie 4,5 s bez pozycji (zliczanie drogi „w tunelu”)
    ahead=await pg.evaluate("()=>Math.max(0,(window.__T||0)-Date.now())")
    await pg.wait_for_timeout(int(ahead)+9000)
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,night=NIGHT,app=APP,ls={'wxMap':'false'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
        where=[];n0=len(logs);k=0
        def mark(w):
            nonlocal n0
            if len(logs)>n0:where.append((w,logs[n0:]));n0=len(logs)
        if MODE=='free':
            co,_=osrm_route((51.1079,17.0385),DST);cum,at=poly(co);L=min(cum[-1],12000)
            d=20.0;i=0
            while d<L:
                pts=[];
                for j in range(10):
                    la,lo,hh=at(d);pts.append([la,lo,hh]);d+=20
                await pg.evaluate(FEED,{'pts':pts,'dt':1000,'v':20});await pg.wait_for_timeout(200)
                if i%3==0:await act(pg,i//3,logs)
                if i%25==24:await gap(pg)
                i+=1;mark(round(d))
        else:
            await plan(pg,*DST)
            for _ in range(60):
                if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
                await pg.wait_for_timeout(500)
            await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
            sid0=await pg.evaluate("()=>route.sid");a=20;i=0
            while a<3000:
                pts=await pg.evaluate(PTS,{'from':a,'to':a+180,'step':20})
                await pg.evaluate(FEED,{'pts':pts,'dt':1000,'v':20});a+=200;await pg.wait_for_timeout(200)
                if MODE=='rot' and i%2==1:
                    await pg.set_viewport_size({'width':844,'height':390} if (i//2)%2==0 else {'width':390,'height':844});await pg.wait_for_timeout(400)
                if i%2==0:await act(pg,i//2,logs)
                i+=1;mark(round(a))
            if MODE=='off':   # zjazd z trasy: 900 m inną drogą (na północ), potem jazda nową trasą
                here=await pg.evaluate("()=>[last.lat,last.lon]")
                co,_=osrm_route(tuple(here),(51.13,17.00));cum,at=poly(co)
                d=20.0
                while d<min(900,cum[-1]-20):
                    pts=[]
                    for j in range(5):
                        la,lo,hh=at(d);pts.append([la,lo,hh]);d+=20
                    await pg.evaluate(FEED,{'pts':pts,'dt':1000,'v':14});await pg.wait_for_timeout(300)
                mark('zjazd')
                for _ in range(40):
                    q=await pg.evaluate("()=>route?route.sid:null")
                    if q and q!=sid0:break
                    await pg.wait_for_timeout(500)
                print('nowa trasa:',q!=sid0,flush=True)
                a=await pg.evaluate("()=>route?route.along||0:0")
                L=await pg.evaluate("()=>route?route.len:0")
                e=min(L-30,a+3000);i=0
                while a<e:
                    pts=await pg.evaluate(PTS,{'from':a,'to':min(e,a+180),'step':20})
                    await pg.evaluate(FEED,{'pts':pts,'dt':1000,'v':20});a+=200;await pg.wait_for_timeout(200)
                    if i%2==0:await act(pg,i//2+3,logs)
                    i+=1;mark(round(a))
            if MODE=='rot':
                await pg.set_viewport_size({'width':390,'height':844});await pg.wait_for_timeout(600)
                q=await pg.evaluate("()=>{const m=document.getElementById('vmap'),r=m.getBoundingClientRect();return [Math.round(r.width),Math.round(r.height),m.width,m.height,innerWidth,innerHeight,devicePixelRatio]}")
                print('po obrotach: mapa',q,flush=True)
        await pg.wait_for_timeout(1500);mark('koniec')
        seen=set()
        for w,l in where:
            for x in l:
                key=x[:140]
                if key in seen:continue
                seen.add(key);print('  przy',w,':',x)
        print(MODE,'BŁĘDÓW:',sum(len(l) for _,l in where),'różnych:',len(seen))
        await b.close()
asyncio.run(main())
