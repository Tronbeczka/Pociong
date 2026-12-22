import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        for W,H in ((390,844),(320,568),(640,360)):
            b,pg,logs=await launch(p,w=W,h=H,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','intro1':None})
            await pg.wait_for_timeout(1600)
            r=await pg.evaluate("()=>{const c=$('intro').querySelector('.ibtns').getBoundingClientRect();return [Math.round(c.left),Math.round(c.top),Math.round(c.width),Math.round(c.height)]}")
            await pg.screenshot(path=f'{OUT}/i_{W}.png',clip={'x':max(0,r[0]-20),'y':max(0,r[1]-80),'width':min(W,r[2]+40),'height':r[3]+100})
            await b.close()
asyncio.run(main())
