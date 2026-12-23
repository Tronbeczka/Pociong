# zrzuty podglądu trasy na mapie (wersja 423): pion 390 i 320 (krótki napis), poziom nocą, karta pociągu nad przyciskami
import asyncio,sys,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];TAG=sys.argv[2] if len(sys.argv)>2 else 'v423'
async def main():
    async with async_playwright() as p:
        for night,(w,h),tc in ((False,(390,844),False),(False,(320,568),False),(True,(844,390),False),(False,(390,844),True)):
            b,pg,logs=await launch(p,w=w,h=h,dpr=2,lat=51.1079,lon=17.0385,app=APP,night=night,ls={'wxMap':'false','xhint':'true'})
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
            await pg.evaluate("()=>{showPlanner();showSug([{title:'Kąty Wrocławskie',sub:'Rynek',label:'Kąty Wrocławskie, Rynek',lat:51.03,lon:16.77}],'to');$('sug').firstChild.click()}")
            for _ in range(60):
                if await pg.evaluate("()=>!!route&&!rerouting&&!!document.querySelector('#altlist .alt')"):break
                await pg.wait_for_timeout(250)
            await pg.wait_for_timeout(800)
            await pg.evaluate("()=>$('pkMap').click()");await pg.wait_for_timeout(1500)
            if tc:
                await pg.evaluate("()=>{const c=$('tcard');c.className='mid';$('tname').textContent='IC 6101 Pogoria';$('tdist').textContent='do przejazdu 2,1 km';$('tmeta').textContent='ok. 3 min';c.style.display='flex';$('curRoad').style.display='flex'}")
                await pg.wait_for_timeout(900)
            await settle(pg,1500)
            await pg.screenshot(path=f'/tmp/shots/{TAG}_{"n" if night else "d"}_{w}{"_tc" if tc else ""}.png')
            print(w,h,night,tc,logs[:2],await pg.evaluate("()=>[$('pkMapBar').className,getComputedStyle($('curRoad')).display,JSON.stringify($('tcard').getBoundingClientRect()),JSON.stringify($('pkMapBar').getBoundingClientRect())]"))
            await b.close()
asyncio.run(main())
