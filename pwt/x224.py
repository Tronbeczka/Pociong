import asyncio,sys,math,os
sys.path.insert(0,'/tmp/pwt')
from h import *
import t_v221 as G
G.RES.update({13:1889.8847321428573*.00028,12:4724.711830357143*.00028,11:9449.423660714287*.00028,10:23623.559151785714*.00028,9:47247.11830357143*.00028,8:94494.23660714286*.00028})
async def run(app):
    G.M['hr']='full'
    async with async_playwright() as p:
        la,lo,hd,tg=roadpos(51.10690,17.04720,('primary','secondary','tertiary'),False)
        b,pg,logs=await launch(p,lat=la,lon=lo,app=app,ls={'ortoOn':'true','wxMap':'false'})
        await pg.context.route('https://mapy.geoportal.gov.pl/**',G.geo)
        await pg.reload(wait_until='load');await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
        await goto(pg,la,lo,hd=0,speed=0,zoom=2.4,tilt=0,wait=800)
        await G.waitHR(pg,30)
        await pg.evaluate("()=>enterFree()")
        for dN,dE in [(-60,0),(0,50),(60,0),(0,-50),(-30,-40)]:
            await pg.evaluate("(a)=>{panN+=a[0];panE+=a[1]}",[dN,dE]);await pg.wait_for_timeout(2500)
        await pg.evaluate("()=>recenter()");await pg.wait_for_timeout(2000)
        for z,tl in [(2.4,0),(1.0,50),(1.0,0),(.5,50)]:
            await cam(pg,z,tl);await pg.wait_for_timeout(3500)
            r=await pg.evaluate("""()=>{const S=$('rot').clientWidth,sh=vShift(S,vd.s,vd.cam);let n=0;for(const o of ORTO.values())if(o.hr&&o.st===1)n++;
              const T=ortoPlan(vd.cam,vd.s,S,vd.kx,sh);const a=[];for(let i=0;i<7;i++){const t0=performance.now();paintVec(vd.cam,sh,vd.s);a.push(Math.round(performance.now()-t0))}a.sort((x,y)=>x-y);
              return {s:+vd.s.toFixed(2),tilt:tiltDeg,vq,cached:n,drawn:T.H.length,std:T.L.length,ms:a}}""")
            print(app.split('/')[-1],r)
        await b.close()
async def main():
    await run('/tmp/app/v223.html');await run('/tmp/app/v224.html')
asyncio.run(main())
