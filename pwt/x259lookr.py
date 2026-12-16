import asyncio,sys,math
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];AT=[int(x) for x in sys.argv[2].split(',')];V=16.7
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=600,h=600,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        co,_=osrm_route((51.1079,17.0385),(51.0300,16.7700));cum,at=poly(co)
        la,lo,hh=at(20)
        await goto(pg,la,lo,hd=hh,speed=V,zoom=1,tilt=0,wait=800)
        await plan(pg,51.0300,16.7700)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        print(await pg.evaluate("()=>JSON.stringify(route.steps.slice(0,12).map(s=>[s.type,s.mod,s.name,Math.round(s.off)]))"))
        for d0 in AT:
            la,lo,hh=at(d0)
            await goto(pg,la,lo,hd=hh,speed=V,zoom=1,tilt=0,wait=1500)
            for k in range(4):
                la,lo,hh=at(d0+V*(k+1));await fix(pg,la,lo,hh,V);await pg.wait_for_timeout(500)
            r=await pg.evaluate("""()=>{const c=curveAhead();if(!c)return {limV,along:Math.round(route.along)};
              const cv=document.createElement('canvas');cv.width=600;cv.height=600;cv.style.cssText='position:fixed;left:0;top:0;z-index:99999;pointer-events:none';
              const g=cv.getContext('2d');const A=routeAt(route,c.st),B=routeAt(route,c.en),P=proj(A[0],A[1]),Q=proj(B[0],B[1]);
              g.fillStyle='red';g.beginPath();g.arc(P.x,P.y,7,0,7);g.fill();g.fillStyle='blue';g.beginPath();g.arc(Q.x,Q.y,7,0,7);g.fill();document.body.appendChild(cv);
              return {st:Math.round(c.st),en:Math.round(c.en),R:Math.round(c.R),ang:Math.round(c.ang),d:Math.round(c.d),limV,along:Math.round(route.along)}}""")
            print(d0,r)
            await pg.screenshot(path=f'/tmp/shots/v259/lookr_{d0}.png')
            await pg.evaluate("()=>{document.querySelectorAll('canvas[style*=\"99999\"]').forEach(e=>e.remove())}")
        await b.close()
asyncio.run(main())
