import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        for W,H in ((844,390),(640,360)):
            b,pg,logs=await launch(p,w=W,h=H,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
            await pg.evaluate("()=>{$('repfab').click()}");await pg.wait_for_timeout(600)
            await pg.screenshot(path=f'{OUT}/rep_{W}.png')
            print(W,await pg.evaluate("()=>{const g=$('repGrid'),bs=[...g.children],sos=$('repSos').getBoundingClientRect();return {cols:getComputedStyle(g).gridTemplateColumns.split(' ').length,ov:bs.filter(b=>b.scrollWidth>b.clientWidth+1).map(b=>b.textContent),sosBottom:Math.round(sos.bottom),H:innerHeight}}"))
            await b.close()
asyncio.run(main())
