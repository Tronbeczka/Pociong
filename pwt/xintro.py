import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        for night in (False,True):
            b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,night=night,ls={'wxMap':'false','intro1':None,'seenVer':None})
            await pg.wait_for_timeout(1500)
            await pg.screenshot(path=f'{OUT}/intro_{"n" if night else "d"}.png')
            h=await pg.evaluate("()=>{const e=$('intro');return e?[getComputedStyle(e).display,e.scrollHeight,e.clientHeight,e.querySelector('.card')&&e.querySelector('.card').scrollHeight]:null}")
            print(night,h)
            await b.close()
asyncio.run(main())
