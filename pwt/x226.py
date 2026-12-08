import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
import x225 as X
async def main():
    async with async_playwright() as p:
        la,lo,hd,tg=roadpos(51.10690,17.04720,('primary','secondary','tertiary'),False)
        b,pg,logs=await launch(p,lat=la,lon=lo,app='/tmp/app/v226.html',ls={'ortoOn':'true','wxMap':'false'})
        await pg.context.route('https://mapy.geoportal.gov.pl/**',X.geo)
        await pg.reload(wait_until='load');await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
        await pg.evaluate("()=>{HR.mode=-1;if(night){night=false;applyNight()}}")
        await goto(pg,la,lo,hd=hd,speed=0,zoom=1.0,tilt=50,wait=1000)
        for k_ in range(3):await fix(pg,la,lo,hd,0);await pg.wait_for_timeout(400)
        await plan(pg,51.104,17.0395);await pg.wait_for_timeout(5000)
        await cam(pg,1.0,50);await pg.wait_for_timeout(3000)
        for tl in (50,0):
            await cam(pg,1.0,tl);await pg.wait_for_timeout(2500)
            for cm in (12,16,20,24):
                await pg.evaluate("(c)=>{CARMIN=c}",cm);await pg.wait_for_timeout(400)
                await pg.screenshot(path=f'/tmp/shots/x226_{tl}_{cm}.png')
        await b.close()
asyncio.run(main())
