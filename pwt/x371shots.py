# zrzuty do manifestu (bogatsze okno instalacji w Chrome na Androidzie): 390×844 @2 = 780×1688, bez żółtej informacji o braku danych testowych
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];os.makedirs(OUT,exist_ok=True)
HIDE="()=>{const s=document.createElement('style');s.textContent='#info,#then{display:none!important}';document.head.appendChild(s)}"
async def drive(pg):
    await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
    await plan(pg,51.03,16.77)
    await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000)
async def main():
    async with async_playwright() as p:
        # 1. planowanie z trasami do wyboru
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','season':'"off"'})
        await pg.evaluate(HIDE);await drive(pg);await pg.wait_for_timeout(800)
        await pg.evaluate("()=>{showPlanner();$('pick').scrollTop=0}");await pg.wait_for_timeout(700)
        await pg.screenshot(path=f'{OUT}/1_plan.png')
        # 2. jazda z trasą
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        for i in range(4):
            await fix(pg,51.1079+i*0.0002,17.0385+i*0.0001,30,13);await pg.wait_for_timeout(400)
        await pg.wait_for_timeout(1500)
        await pg.screenshot(path=f'{OUT}/2_jazda.png')
        # 3. alarm „Nadjeżdża pociąg”
        await pg.evaluate("()=>{alarm.dis=null;window.__alT=setInterval(()=>showAlarm(35,420,'demo'),400);showAlarm(35,420,'demo')}");await pg.wait_for_timeout(900)
        await pg.screenshot(path=f'{OUT}/3_alarm.png')
        await pg.evaluate("()=>{clearInterval(window.__alT);$('alOk').click()}")
        await b.close()
        # 4. noc
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,night=True,ls={'wxMap':'false','xhint':'true','season':'"off"'})
        await pg.evaluate(HIDE);await drive(pg)
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        for i in range(4):
            await fix(pg,51.1079+i*0.0002,17.0385+i*0.0001,30,13);await pg.wait_for_timeout(400)
        await pg.wait_for_timeout(1500)
        await pg.screenshot(path=f'{OUT}/4_noc.png')
        await b.close()
asyncio.run(main())
