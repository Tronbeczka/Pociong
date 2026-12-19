# scenariusz: trasa wyznaczona, potem zanika internet (wszystkie zapytania o trasę kończą się błędem), kierowca zjeżdża z trasy i jedzie 1,5 km inną drogą,
# potem internet wraca. Co mówi aplikacja, ile razy, co pokazuje baner?
import asyncio,sys
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1]
FEED="""(a)=>{try{dr=null;drOn=false}catch(e){}const T0=Math.max(window.__T||0,Date.now(),(last&&last.t)||0);let k=0;
  for(const q of a.pts){k++;window.__T=T0+k*a.dt;onPos({coords:{latitude:q[0],longitude:q[1],speed:a.v,heading:q[2],accuracy:5},timestamp:window.__T})}}"""
PTS="(a)=>{const out=[];for(let s=a.from;s<=a.to+.1;s+=a.step){const p=routeAt(route,s),q=routeAt(route,Math.min(route.len,s+6)),r=routeAt(route,Math.max(0,s-6));out.push([p[0],p[1],bear(r[0],r[1],q[0],q[1])])}return out}"
ST="()=>({sid:route&&route.sid,al:route&&Math.round(route.along),off:route&&Math.round(route.off||0),txt:nav&&nav.txt,rr:rerouting,ban:$('big').textContent.slice(0,50),sub:$('sub').textContent.slice(0,60)})"
NET={'off':False}
async def main():
    async with async_playwright() as p:
        async def cut(route,req):
            if NET['off']:await route.abort('internetdisconnected')
            else:await route.fallback()
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        await pg.route('**/*',cut)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(t){if(t!==undefined)window.__sp.push([Math.round((route&&route.along)||0),Math.round(performance.now()/1000),t]);return o.apply(this,arguments)}}")
        await plan(pg,51.03,16.77)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        a=20
        while a<3000:
            pts=await pg.evaluate(PTS,{'from':a,'to':a+180,'step':20})
            await pg.evaluate(FEED,{'pts':pts,'dt':1000,'v':20});a+=200;await pg.wait_for_timeout(100)
        print('na trasie',await pg.evaluate(ST),flush=True)
        NET['off']=True
        here=await pg.evaluate("()=>[last.lat,last.lon]")
        co,_=osrm_route(tuple(here),(51.13,17.00));cum,at=poly(co)
        d=20.0;i=0
        while d<min(1500,cum[-1]-20):
            pts=[]
            for j in range(5):
                la,lo,hh=at(d);pts.append([la,lo,hh]);d+=20
            await pg.evaluate(FEED,{'pts':pts,'dt':1000,'v':14});await pg.wait_for_timeout(700)
            i+=1
            if i%3==0:print(round(d),await pg.evaluate(ST),flush=True)
        await pg.wait_for_timeout(3000)
        print('bez sieci, koniec',await pg.evaluate(ST),flush=True)
        NET['off']=False
        for k in range(6):
            pts=[]
            for j in range(5):
                la,lo,hh=at(d);pts.append([la,lo,hh]);d+=20
            await pg.evaluate(FEED,{'pts':pts,'dt':1000,'v':14});await pg.wait_for_timeout(1500)
        print('sieć wróciła',await pg.evaluate(ST),flush=True)
        sp=await pg.evaluate("()=>window.__sp")
        print('== głos (trasa_m, czas_s, tekst):')
        for x in sp:print('  ',x)
        print('błędy:',logs[:4])
        await b.close()
asyncio.run(main())
