# zapis wszystkich komunikatów głosowych i tekstów banera na całej trasie (OSRM albo TomTom) – do przeczytania, czy nic nie brzmi źle
import asyncio,sys
sys.path.insert(0,'/tmp/pwt')
from h import *
import ttstub
APP=sys.argv[1];TT='tt' in sys.argv[2:]
DST=(51.0300,16.7700)
FEED="""(a)=>{try{dr=null;drOn=false}catch(e){}const T0=Math.max(window.__T||0,Date.now(),(last&&last.t)||0);let k=0;
  for(const q of a.pts){k++;window.__T=T0+k*a.dt;onPos({coords:{latitude:q[0],longitude:q[1],speed:a.v,heading:q[2],accuracy:5},timestamp:window.__T})}}"""
PTS="(a)=>{const out=[];for(let s=a.from;s<=a.to+.1;s+=a.step){const p=routeAt(route,s),q=routeAt(route,Math.min(route.len,s+6)),r=routeAt(route,Math.max(0,s-6));out.push([p[0],p[1],bear(r[0],r[1],q[0],q[1])])}return out}"
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'},routes=[('https://api.tomtom.com/routing/**',ttstub.handler)] if TT else None)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(t){if(t!==undefined)window.__sp.push([Math.round((route&&route.along)||0),t]);return o.apply(this,arguments)}}")
        await plan(pg,*DST)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        L=await pg.evaluate("()=>route.len");a=20;ban=[];prev=None
        while a<L-25 and await pg.evaluate("()=>!!route"):
            v=14 if a<6000 or a>L-5000 else 31
            pts=await pg.evaluate(PTS,{'from':a,'to':min(L-20,a+v*4),'step':v})
            await pg.evaluate(FEED,{'pts':pts,'dt':1000,'v':v});a+=v*5
            await pg.wait_for_timeout(120)
            x=await pg.evaluate("()=>[$('big').textContent,$('sub').textContent]")
            if x!=prev:ban.append((round(a),x));prev=x
        await pg.wait_for_timeout(1500)
        sp=await pg.evaluate("()=>window.__sp")
        print('== GŁOS (%s)'%('TomTom' if TT else 'OSRM'))
        for al,t in sp:print('%6d  %s'%(al,t))
        print('== BANER')
        for al,x in ban:print('%6d  %s | %s'%(al,x[0][:60],x[1][:90]))
        print('błędy:',logs[:3])
        await b.close()
asyncio.run(main())
