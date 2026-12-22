# tryb HUD: pion 390×844 i poziom 844×390, zwykły stan i ostrzeżenie (baner „bad”)
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        for W,H in ((390,844),(844,390)):
            b,pg,logs=await launch(p,w=W,h=H,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
            await plan(pg,51.03,16.77)
            await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000)
            await pg.evaluate("()=>{$('pick').style.display='none'}")
            for i in range(3):
                await fix(pg,51.1079+i*0.0002,17.0385+i*0.0001,30,12);await pg.wait_for_timeout(400)
            await pg.evaluate("()=>{$('hudBtn').onclick();updLimit=()=>{};const L=$('lim');L.style.display='flex';$('limv').textContent='50';$('speed').classList.add('over');$('spd').textContent='58'}");await pg.wait_for_timeout(1200)
            await pg.screenshot(path=f'{OUT}/hud_{W}.png')
            await pg.evaluate("()=>{setBanner('bad','Pociąg za 40 s','Przejazd za 300 m')}");await pg.wait_for_timeout(800)
            await pg.screenshot(path=f'{OUT}/hudbad_{W}.png')
            print(W,[l for l in logs if 'pageerror' in l][:3])
            await b.close()
asyncio.run(main())
