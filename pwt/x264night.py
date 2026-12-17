import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,night=True,app='/tmp/app/v265.html',ls={'wxMap':'false'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
        await plan(pg,51.03,16.77)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        await fix(pg,51.1079,17.0385,30,10);await pg.wait_for_timeout(600)
        await pg.evaluate("()=>{const q=routeAt(route,route.along+900);route.xs=(route.xs||[]).concat([{id:'n1',lat:q[0],lon:q[1],br:'full'}])}")
        await pg.evaluate("()=>$('banner').click()");await pg.wait_for_timeout(500)
        await pg.screenshot(path='/tmp/shots/v264/night.png')
        await b.close()
asyncio.run(main())
