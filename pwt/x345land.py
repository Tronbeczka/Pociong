# poziom 640×360: baner z ostrzeżeniem, karta czekania na przejeździe, tablica przejazdu, „Gdzie jestem”, planer – dzień
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];W=int(sys.argv[3]);H=int(sys.argv[4]);os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=W,h=H,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        await plan(pg,51.03,16.77)
        await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000)
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        for i in range(3):
            await fix(pg,51.1079+i*0.0002,17.0385+i*0.0001,30,12);await pg.wait_for_timeout(400)
        await pg.evaluate("()=>{setBanner('bad','Pociąg za 40 s','Przejazd za 300 m · rogatki mogą się zamykać')}");await pg.wait_for_timeout(400)
        await pg.screenshot(path=f'{OUT}/a_baner.png')
        await pg.evaluate("()=>{showWait({t:{id:'IC 1234 Kraków → Wrocław',speed:80},a:{c:{id:'xw',lat:51.11,lon:17.04,br:'full'}},r:{q:'live',v:20}},60,2,null);$('wait').style.display='block'}");await pg.wait_for_timeout(400)
        await pg.screenshot(path=f'{OUT}/b_czekanie.png')
        await pg.evaluate("()=>{$('wait').style.display='none';const x=(route&&route.xs||[])[0]||[...xAll.values()][0]||{id:'bx',lat:51.11,lon:17.04,br:'full'};showBoard(x)}");await pg.wait_for_timeout(600)
        await pg.screenshot(path=f'{OUT}/c_tablica.png')
        await pg.evaluate("()=>{$('xBoard').style.display='none';showWhere()}");await pg.wait_for_timeout(700)
        await pg.screenshot(path=f'{OUT}/d_gdzie.png')
        await pg.evaluate("()=>{$('xBoardX').click();showPlanner()}");await pg.wait_for_timeout(600)
        await pg.screenshot(path=f'{OUT}/e_planer.png')
        print([l for l in logs if 'pageerror' in l][:3])
        await b.close()
asyncio.run(main())
