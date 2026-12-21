# zrzut: planer po „jedź do domu” – odliczanie na „Jedź”; dzień / noc
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];NIGHT='night' in sys.argv[3:];os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,night=NIGHT,ls={'wxMap':'false','xhint':'true'})
        await pg.evaluate("()=>{places.home={label:'Dom, Wrocław',lat:51.12,lon:17.05}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        await pg.evaluate("()=>{$('closeNav').click()}");await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{window.voiceCmd('jedź do domu')}")
        for _ in range(60):
            if await pg.evaluate("()=>/·/.test($('go').textContent)"):break
            await pg.wait_for_timeout(250)
        await pg.wait_for_timeout(1300)
        await pg.screenshot(path=f'{OUT}/odliczanie.png')
        print(await pg.evaluate("()=>$('go').textContent"),[l for l in logs if 'pageerror' in l][:3])
        await b.close()
asyncio.run(main())
