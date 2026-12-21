# planer: „Więcej opcji” otwarte (320 px), osiągnięcia; dzień
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];W=int(sys.argv[3]);H=int(sys.argv[4]);os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=W,h=H,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        await pg.evaluate("()=>{showPlanner();$('more').open=true}");await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{$('more').scrollIntoView({block:'start'})}");await pg.wait_for_timeout(300)
        await pg.screenshot(path=f'{OUT}/wiecej1.png')
        await pg.evaluate("()=>{$('cmpdep').scrollIntoView({block:'end'})}");await pg.wait_for_timeout(300)
        await pg.screenshot(path=f'{OUT}/wiecej2.png')
        await pg.evaluate("()=>{$('pick').style.display='none';$('achOpen').click()}");await pg.wait_for_timeout(700)
        await pg.screenshot(path=f'{OUT}/osiagniecia.png')
        print([l for l in logs if 'pageerror' in l][:3])
        await b.close()
asyncio.run(main())
