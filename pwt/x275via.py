# scenariusz: przystanek 300 m obok trasy, kierowca go pomija (jedzie dalej pierwotną trasą) – co robi aplikacja?
import asyncio,sys
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1]
FEED="""(a)=>{try{dr=null;drOn=false}catch(e){}const T0=Math.max(window.__T||0,Date.now(),(last&&last.t)||0);let k=0;
  for(const q of a.pts){k++;window.__T=T0+k*a.dt;onPos({coords:{latitude:q[0],longitude:q[1],speed:a.v,heading:q[2],accuracy:5},timestamp:window.__T})}}"""
PTS0="(a)=>{const R=window.R0,out=[];for(let s=a.from;s<=a.to+.1;s+=a.step){const p=routeAt(R,s),q=routeAt(R,Math.min(R.len,s+6)),r=routeAt(R,Math.max(0,s-6));out.push([p[0],p[1],bear(r[0],r[1],q[0],q[1])])}return out}"
ST="()=>({sid:route&&route.sid,via:viaList.length,al:route&&Math.round(route.along),len:route&&Math.round(route.len),off:route&&Math.round(route.off||0),txt:nav&&nav.txt,rr:rerouting})"
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
        await plan(pg,51.03,16.77)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}window.R0={pts:route.pts,cum:route.cum,len:route.len}}")
        pts=await pg.evaluate(PTS0,{'from':20,'to':1800,'step':30})
        for k in range(0,len(pts),10):await pg.evaluate(FEED,{'pts':pts[k:k+10],'dt':1500,'v':20});await pg.wait_for_timeout(80)
        # przystanek 300 m w bok od trasy przy 3 km
        v=await pg.evaluate("""()=>{const R=window.R0,d=3000,a=routeAt(R,d-15),b=routeAt(R,d+15),q=routeAt(R,d),h=(bear(a[0],a[1],b[0],b[1])+90)*Math.PI/180,m=300;
          const o={lat:q[0]+m*Math.cos(h)/111195,lon:q[1]+m*Math.sin(h)/(111195*Math.cos(q[0]*Math.PI/180))};pdAddStop(o,'Stacja testowa');return o}""")
        for _ in range(30):
            if await pg.evaluate("()=>!rerouting"):break
            await pg.wait_for_timeout(300)
        print('po dodaniu przystanku',await pg.evaluate(ST))
        # jazda dalej pierwotną trasą – przystanek pominięty
        a=1800
        while a<6000:
            pts=await pg.evaluate(PTS0,{'from':a,'to':a+180,'step':20})
            await pg.evaluate(FEED,{'pts':pts,'dt':1000,'v':15});a+=200;await pg.wait_for_timeout(250)
            print(a,await pg.evaluate(ST))
        await pg.wait_for_timeout(2000)
        print('koniec',await pg.evaluate(ST))
        await b.close()
asyncio.run(main())
