import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
import ttstub
APP=sys.argv[1];OUT=sys.argv[2];os.makedirs(OUT,exist_ok=True)
async def main():
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://api.tomtom.com/routing/**',ttstub.handler)])
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=600)
        await pg.evaluate("()=>{F.to.pt={lat:51.03,lon:16.77,label:'Sobótka'};F.to.el.value='Sobótka';showPlanner()}")
        await pg.wait_for_timeout(800);await pg.screenshot(path=f'{OUT}/a_planner.png')
        await pg.evaluate("()=>$('go').click()");await pg.wait_for_timeout(4000)
        await pg.screenshot(path=f'{OUT}/b_after_go.png')
        print(await pg.evaluate("()=>({alts:planRoute.alts&&planRoute.alts.length,pv:!!window.preview,nav:!!nav,pick:getComputedStyle($('pick')).display})"))
        await b.close()
asyncio.run(main())
