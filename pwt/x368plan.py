# planowanie trasy w poziomie (640×360, 844×390): pusty planer i po wyznaczeniu trasy
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        for W,H in ((640,360),(844,390)):
            b,pg,logs=await launch(p,w=W,h=H,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
            await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(600)
            await pg.screenshot(path=f'{OUT}/a_{W}.png')
            await plan(pg,51.03,16.77)
            await pg.wait_for_function("()=>!!route",timeout=40000);await pg.wait_for_timeout(800)
            await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(600)
            await pg.screenshot(path=f'{OUT}/b_{W}.png')
            print(W,[l for l in logs if 'pageerror' in l][:3])
            await b.close()
asyncio.run(main())
