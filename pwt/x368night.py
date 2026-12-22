# noc: wyszukiwarka ze znaczkami, panel zgłoszeń z ✕, okienko „Jechać do: Kraków?”, „Zanim ruszysz” z wyjaśnieniem o lokalizacji
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];os.makedirs(OUT,exist_ok=True)
STUB="""(()=>{try{const q=navigator.permissions.query.bind(navigator.permissions);navigator.permissions.query=d=>d&&d.name==='geolocation'?Promise.resolve({state:'prompt'}):q(d)}catch(e){}})()"""
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,night=True,ls={'wxMap':'false','xhint':'true'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=900)
        await pg.evaluate("()=>{$('srchfab').click()}")
        for _ in range(40):
            if await pg.evaluate("()=>$('srchAlong').querySelectorAll('.ch button').length"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>$('srchAlong').querySelector('.ch button').click()");await pg.wait_for_timeout(300)
        await pg.screenshot(path=f'{OUT}/a_szukaj.png',clip={'x':0,'y':0,'width':390,'height':330})
        await pg.evaluate("()=>{pdClose();$('repfab').click()}");await pg.wait_for_timeout(500)
        await pg.screenshot(path=f'{OUT}/b_zglos.png',clip={'x':0,'y':300,'width':390,'height':544})
        await pg.evaluate("()=>{$('repCancel').click();evToast('🧭 Jechać do: Kraków?','małopolskie · 236 km stąd',[['Jedź',()=>{}],['Nie',()=>{}]],15000)}");await pg.wait_for_timeout(400)
        await pg.screenshot(path=f'{OUT}/c_kokienko.png',clip={'x':0,'y':0,'width':390,'height':330})
        await b.close()
        b,pg,logs2=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,night=True,ls={'wxMap':'false','xhint':'true','intro1':None})
        await pg.context.add_init_script(STUB);await pg.evaluate("()=>{localStorage.removeItem('intro1')}");await pg.reload();await pg.wait_for_timeout(2500)
        await pg.screenshot(path=f'{OUT}/d_intro.png')
        print([l for l in logs+logs2 if 'pageerror' in l][:3])
        await b.close()
asyncio.run(main())
