# przegląd ekranów: planer z wariantami, tablica przejazdu, osiągnięcia, statystyki, historia – zrzuty do obejrzenia
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];NIGHT='night' in sys.argv[3:];os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,night=NIGHT,ls={'wxMap':'false','xhint':'true'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=600)
        await plan(pg,51.03,16.77);await pg.wait_for_timeout(5000)
        await pg.screenshot(path=f'{OUT}/planner.png')
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        await pg.evaluate("()=>{const x=(route&&route.xs||[])[0]||[...xAll.values()][0];if(x)showBoard(x)}");await pg.wait_for_timeout(600)
        await pg.screenshot(path=f'{OUT}/board.png')
        await pg.evaluate("()=>{$('xBoard').style.display='none';$('achOpen').click()}");await pg.wait_for_timeout(600)
        await pg.screenshot(path=f'{OUT}/ach.png')
        await pg.evaluate("()=>{$('achv').classList.remove('open');$('xstat').click()}");await pg.wait_for_timeout(600)
        await pg.screenshot(path=f'{OUT}/xstat.png')
        await pg.evaluate("()=>{const h=$('histbox');if(h)h.style.display='none';$('hist').click()}");await pg.wait_for_timeout(600)
        await pg.screenshot(path=f'{OUT}/hist.png')
        print(logs[:3])
        await b.close()
asyncio.run(main())
