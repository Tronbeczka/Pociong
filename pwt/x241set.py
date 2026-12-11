import asyncio,sys
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1]
async def main():
    async with async_playwright() as p:
        for n in (False,True):
            b,pg,logs=await launch(p,app=APP,night=n)
            await goto(pg,51.1079,17.0385,hd=0,speed=0,zoom=1,tilt=50,wait=800)
            await pg.evaluate("()=>{$('evToast').style.display='none';openSettings();setCat('look')}");await pg.wait_for_timeout(500)
            await pg.screenshot(path=f'/tmp/shots/set241_{"n" if n else "d"}.png')
            await b.close()
asyncio.run(main())
