import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
import t_v221 as G
async def run(app):
    async with async_playwright() as p:
        la,lo,hd,tg=roadpos(51.10690,17.04720,('primary','secondary','tertiary'),False)
        G.M['hr']='full'
        b,pg,logs=await launch(p,lat=la,lon=lo,app=app,ls={'ortoOn':'true','wxMap':'false'})
        await pg.context.route('https://mapy.geoportal.gov.pl/**',G.geo)
        await pg.reload(wait_until='load');await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
        await goto(pg,la,lo,hd=hd,speed=0,zoom=1.0,tilt=50,wait=1500);await G.waitHR(pg,40)
        M="()=>{const r=$('carIcon').getBoundingClientRect();return [Math.round(r.width*10)/10,Math.round(r.height*10)/10,ortoShow,!!route]}"
        out=[await pg.evaluate(M)]
        for k_ in range(3):await fix(pg,la,lo,hd,0);await pg.wait_for_timeout(400)
        await plan(pg,51.104,17.0395);await pg.wait_for_timeout(5000);await cam(pg,1.0,50);await pg.wait_for_timeout(2500)
        out.append(await pg.evaluate(M))
        print(os.path.basename(app),out)
        await b.close()
async def main():
    await run('/tmp/app/v224.html');await run('/tmp/app/v227.html')
asyncio.run(main())
