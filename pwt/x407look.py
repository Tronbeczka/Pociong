# zrzuty planera po wyborze celu (wersja 407): trasa od razu w planerze – pion dzień/noc, poziom
import asyncio,sys,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];TAG=sys.argv[2] if len(sys.argv)>2 else 'v407'
async def main():
    async with async_playwright() as p:
        for night,(w,h) in ((False,(390,844)),(True,(390,844)),(False,(844,390))):
            b,pg,logs=await launch(p,w=w,h=h,dpr=2,lat=51.1079,lon=17.0385,app=APP,night=night,ls={'wxMap':'false','xhint':'true'})
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
            await pg.evaluate("()=>{showPlanner();showSug([{title:'Kąty Wrocławskie',sub:'Rynek',label:'Kąty Wrocławskie, Rynek',lat:51.03,lon:16.77}],'to');$('sug').firstChild.click()}")
            for _ in range(60):
                if await pg.evaluate("()=>!!route&&!rerouting&&$('rinfo').textContent.indexOf('Trasa:')>=0&&!!document.querySelector('#altlist .alt')"):break
                await pg.wait_for_timeout(250)
            await pg.wait_for_timeout(1500)
            await pg.evaluate("()=>{try{$('altlist').scrollIntoView({block:'center'})}catch(e){}}");await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'/tmp/shots/{TAG}_{"n" if night else "d"}_{w}.png')
            print(w,night,logs[:2])
            await b.close()
asyncio.run(main())
