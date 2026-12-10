import asyncio,sys
sys.path.insert(0,'/tmp/pwt')
from h import *
import h as H
APP=sys.argv[1]
A=(51.1079,17.0385)
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,lat=A[0],lon=A[1],app=APP)
        H.SYNTH_ROUTE=[(A[0]+k*0.7194/80,A[1]) for k in range(81)]
        await goto(pg,A[0],A[1],hd=0,speed=0,zoom=1.6,tilt=0,wait=1200)
        await plan(pg,A[0]+0.7194,A[1]);await pg.wait_for_timeout(4000)
        await pg.evaluate("()=>{$('evToast').style.display='none';try{showPlanner()}catch(e){}}");await pg.wait_for_timeout(600)
        await pg.screenshot(path='/tmp/shots/long238_plan.png')
        await pg.evaluate("()=>{try{hidePlanner()}catch(e){}}");await pg.wait_for_timeout(600)
        await pg.screenshot(path='/tmp/shots/long238_map.png')
        await b.close()
asyncio.run(main())
