# podgląd manewru z listy „Przed nami” (pion)
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        await plan(pg,51.03,16.77)
        await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000)
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        for i in range(3):
            await fix(pg,51.1079+i*0.0002,17.0385+i*0.0001,30,12);await pg.wait_for_timeout(300)
        await pg.evaluate("()=>{stepListOpen()}");await pg.wait_for_timeout(500)
        await pg.screenshot(path=f'{OUT}/a_lista.png')
        await pg.evaluate("()=>{const rows=[...$('stepList').querySelectorAll('.slL>div.pv')];rows[2].click()}");await pg.wait_for_timeout(3500)
        await pg.screenshot(path=f'{OUT}/b_podglad.png')
        print([l for l in logs if 'pageerror' in l][:3])
        await b.close()
asyncio.run(main())
