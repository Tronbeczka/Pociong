# alarm „Nadjeżdża pociąg” i lista „Przed nami” na małym ekranie (320×568) i w poziomie (640×360); dzień / noc
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];NIGHT='night' in sys.argv[3:];os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        for W,H in ((320,568),(640,360)):
            b,pg,logs=await launch(p,w=W,h=H,dpr=2,lat=51.1079,lon=17.0385,app=APP,night=NIGHT,ls={'wxMap':'false','xhint':'true'})
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
            await plan(pg,51.03,16.77)
            await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000)
            await pg.evaluate("()=>{$('pick').style.display='none'}")
            for i in range(3):
                await fix(pg,51.1079+i*0.0002,17.0385+i*0.0001,30,12);await pg.wait_for_timeout(400)
            await pg.evaluate("()=>{$('alarmOn').checked=true;showAlarm(35,320,'tx')}");await pg.wait_for_timeout(500)
            await pg.screenshot(path=f'{OUT}/alarm_{W}.png')
            await pg.evaluate("()=>{$('alOk').click()}");await pg.wait_for_timeout(300)
            await pg.evaluate("()=>{try{stepListOpen()}catch(e){}}");await pg.wait_for_timeout(700)
            await pg.screenshot(path=f'{OUT}/lista_{W}.png')
            print(W,[l for l in logs if 'pageerror' in l][:3])
            await b.close()
asyncio.run(main())
