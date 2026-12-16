# zrzuty mapy w miejscach ostrzeżeń (bez trasy) z narysowanym śladem drogi i łukiem
import asyncio,sys,math
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];AT=[int(x) for x in sys.argv[2].split(',')];V=16.7
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=600,h=600,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        co,_=osrm_route((51.1079,17.0385),(51.0300,16.7700));cum,at=poly(co)
        for d0 in AT:
            la,lo,hh=at(d0)
            await goto(pg,la,lo,hd=hh,speed=V,zoom=1,tilt=0,wait=1500)
            for k in range(3):
                la,lo,hh=at(d0+V*(k+1));await fix(pg,la,lo,hh,V);await pg.wait_for_timeout(400)
            r=await pg.evaluate("""()=>{const T=lastTrace;if(!T)return null;const c=curveAheadTrace(T,last);
              const cv=document.createElement('canvas');cv.width=600;cv.height=600;cv.style.cssText='position:fixed;left:0;top:0;z-index:99999;pointer-events:none';
              const g=cv.getContext('2d');g.lineWidth=4;g.strokeStyle='rgba(255,0,255,.8)';g.beginPath();
              T.main.pts.forEach((q,i)=>{const P=proj(T.D.lat+q[1]/111195,T.D.lon+q[0]/T.kx);if(!P)return;i?g.lineTo(P.x,P.y):g.moveTo(P.x,P.y)});g.stroke();
              if(c){const P=proj(c.lat,c.lon),Q=proj(c.lat2,c.lon2);g.fillStyle='red';g.beginPath();g.arc(P.x,P.y,7,0,7);g.fill();g.fillStyle='blue';g.beginPath();g.arc(Q.x,Q.y,7,0,7);g.fill()}
              document.body.appendChild(cv);return c&&{d:Math.round(c.d),R:Math.round(c.R),ang:Math.round(c.ang),len:Math.round(T.main.len),end:T.main.end}}""")
            print(d0,r)
            await pg.screenshot(path=f'/tmp/shots/v259/look_{d0}.png')
            await pg.evaluate("()=>{document.querySelectorAll('canvas[style*=\"99999\"]').forEach(e=>e.remove())}")
        await b.close()
asyncio.run(main())
