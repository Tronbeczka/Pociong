import asyncio,sys
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2]
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=1000)
        await pg.evaluate("()=>{showPlanner();F.to.pt={lat:51.0905,lon:17.068,label:'Cel'};F.to.el.value='Krakowska 100';planRoute()}")
        for _ in range(60):
            n=await pg.evaluate("()=>document.querySelectorAll('#altlist .alt').length")
            ok=await pg.evaluate("()=>[...document.querySelectorAll('#altlist .alt .rcx span')].every(e=>!/Sprawdzam/.test(e.textContent))")
            if n>=2 and ok:break
            await pg.wait_for_timeout(500)
        await pg.wait_for_timeout(1500)
        await pg.screenshot(path=OUT)
        await b.close()
asyncio.run(main())
