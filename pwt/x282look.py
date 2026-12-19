import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        for night in (False,True):
            b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,night=night,ls={'wxMap':'false','xhint':'true'})
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=600)
            await pg.evaluate("()=>evToast('🪫 Bateria 19% – tryb oszczędny','Mniej animacji, bez rzeźby terenu. Wyłączy się po podłączeniu ładowarki.',[],60000)")
            await pg.wait_for_timeout(500)
            await pg.screenshot(path=f'{OUT}/bat_{"n" if night else "d"}.png',clip={'x':0,'y':0,'width':390,'height':300})
            await b.close()
asyncio.run(main())
