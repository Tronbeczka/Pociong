import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        for W,H in ((640,360),(568,320),(844,390),(320,568)):
            b,pg,logs=await launch(p,w=W,h=H,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
            await pg.wait_for_timeout(2000);await pg.evaluate("()=>{$('alarmOn').checked=true;showAlarm(35,320,'tx')}");await pg.wait_for_timeout(500)
            await pg.screenshot(path=f'{OUT}/alarm_{W}x{H}.png')
            await b.close()
asyncio.run(main())
