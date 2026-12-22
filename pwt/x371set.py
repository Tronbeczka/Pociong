import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        for W,H in ((640,360),(844,390)):
            b,pg,logs=await launch(p,w=W,h=H,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
            await pg.evaluate("()=>{openSettings()}");await pg.wait_for_timeout(600)
            await pg.screenshot(path=f'{OUT}/set_{W}.png')
            print(W,await pg.evaluate("()=>[...$('settings').querySelectorAll('.sHead,#sFindW,#achOpen,#setHome')].map(e=>e.id+':'+Math.round(e.getBoundingClientRect().top)+'-'+Math.round(e.getBoundingClientRect().bottom))"))
            await b.close()
asyncio.run(main())
