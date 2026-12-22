# pierwsze uruchomienie (bez zgody na lokalizację): „Zanim ruszysz” z wyjaśnieniem; wyszukiwarka – znaczki z liczbą miejsc
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];os.makedirs(OUT,exist_ok=True)
STUB="""(()=>{try{const q=navigator.permissions.query.bind(navigator.permissions);navigator.permissions.query=d=>d&&d.name==='geolocation'?Promise.resolve({state:'prompt'}):q(d)}catch(e){}})()"""
async def main():
    async with async_playwright() as p:
        for W,H in ((390,844),(640,360)):
            b,pg,logs=await launch(p,w=W,h=H,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','intro1':None})
            await pg.context.add_init_script(STUB);await pg.evaluate("()=>{localStorage.removeItem('intro1')}");await pg.reload()
            await pg.wait_for_timeout(2500);await pg.screenshot(path=f'{OUT}/intro_{W}.png')
            await b.close()
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
        await pg.evaluate("()=>{$('srchfab').click()}")
        for _ in range(40):
            if await pg.evaluate("()=>$('srchAlong').querySelectorAll('.ch button').length"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>$('srchAlong').querySelector('.ch button').click()");await pg.wait_for_timeout(300)
        await pg.screenshot(path=f'{OUT}/szukaj.png',clip={'x':0,'y':0,'width':390,'height':420})
        print([l for l in logs if 'pageerror' in l][:3])
        await b.close()
asyncio.run(main())
