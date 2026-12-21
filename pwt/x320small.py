# małe ekrany (320×568 i 360×640): ekran startowy, planer, ustawienia, nawigacja, tablica przejazdu, „Gdzie jestem”, przykłady poleceń
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];W=int(sys.argv[3]);H=int(sys.argv[4]);NIGHT='night' in sys.argv[5:];os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=W,h=H,dpr=2,lat=51.1079,lon=17.0385,app=APP,night=NIGHT,ls={'wxMap':'false','xhint':'true'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=600)
        await pg.screenshot(path=f'{OUT}/a_start.png')
        await pg.evaluate("()=>{try{showPlanner()}catch(e){}}");await pg.wait_for_timeout(500)
        await pg.screenshot(path=f'{OUT}/b_planer.png')
        await plan(pg,51.03,16.77)
        await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000);await pg.wait_for_timeout(1500)
        await pg.screenshot(path=f'{OUT}/c_planer_trasa.png')
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        for i in range(3):
            await fix(pg,51.1079+i*0.0002,17.0385+i*0.0001,30,12);await pg.wait_for_timeout(400)
        await pg.wait_for_timeout(1200)
        await pg.screenshot(path=f'{OUT}/d_nawigacja.png')
        await pg.evaluate("()=>{const x=(route&&route.xs||[])[0]||[...xAll.values()][0];if(x)showBoard(x)}");await pg.wait_for_timeout(700)
        await pg.screenshot(path=f'{OUT}/e_tablica.png')
        await pg.evaluate("()=>{$('xBoard').style.display='none';try{showWhere()}catch(e){}}");await pg.wait_for_timeout(900)
        await pg.screenshot(path=f'{OUT}/f_gdzie.png')
        await pg.evaluate("()=>{try{$('xBoardX').click()}catch(e){};try{voiceHelp()}catch(e){}}");await pg.wait_for_timeout(600)
        await pg.screenshot(path=f'{OUT}/g_pomoc.png')
        await pg.evaluate("()=>{if($('dlg').classList.contains('open'))$('dlgOk').click();openSettings()}");await pg.wait_for_timeout(700)
        await pg.screenshot(path=f'{OUT}/h_ustawienia.png')
        print([l for l in logs if 'pageerror' in l][:3])
        await b.close()
asyncio.run(main())
