# przegląd ekranów w pionie 390×844 (dzień): mapa, planowanie, jazda, „Przed nami”, pomoc głosowa, „Co nowego”, historia, osiągnięcia, tablica przejazdu
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];NIGHT='night' in sys.argv[3:];os.makedirs(OUT,exist_ok=True)
async def shot(pg,nm):await pg.wait_for_timeout(500);await pg.screenshot(path=f'{OUT}/{nm}.png')
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,night=NIGHT,ls={'wxMap':'false','xhint':'true','season':'"off"','hist':json.dumps([{'to':'Kraków, Rynek Główny','t':1766300000000,'km':271.4,'min':176,'est':170}])})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=800)
        await shot(pg,'01_mapa')
        await pg.evaluate("()=>{showPlanner()}");await shot(pg,'02_planer')
        await plan(pg,51.03,16.77);await pg.wait_for_function("()=>!!route",timeout=40000)
        await pg.evaluate("()=>{showPlanner();$('pick').scrollTop=0}");await shot(pg,'03_trasy')
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        for i in range(4):
            await fix(pg,51.1079+i*0.0002,17.0385+i*0.0001,30,13);await pg.wait_for_timeout(350)
        await shot(pg,'04_jazda')
        await pg.evaluate("()=>{stepListOpen()}");await shot(pg,'05_przed_nami')
        await pg.evaluate("()=>{stepListClose();voiceHelp()}");await shot(pg,'06_pomoc_glosowa')
        await pg.evaluate("()=>{$('dlgOk').click();newsShow(340)}");await shot(pg,'07_co_nowego')
        await pg.evaluate("()=>{$('dlgOk').click();$('hist').onclick()}");await shot(pg,'08_historia')
        await pg.evaluate("()=>{$('histbox').style.display='none';openSettings();$('achOpen').click()}");await shot(pg,'09_osiagniecia')
        await pg.evaluate("()=>{$('achBack').click();closeSettings();showWhere()}");await shot(pg,'10_gdzie_jestem')
        print([l for l in logs if 'pageerror' in l][:3])
        await b.close()
asyncio.run(main())
