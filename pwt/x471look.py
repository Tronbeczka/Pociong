import asyncio,sys,json,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1]
async def main():
    async with async_playwright() as p:
        for night in (False,True):
            b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,night=night,ls={'wxMap':'false','xhint':'true'})
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
            await pg.evaluate("()=>{showPlanner();showSug([{title:'Kąty Wrocławskie',sub:'Rynek',label:'Kąty Wrocławskie, Rynek',lat:51.03,lon:16.77}],'to');$('sug').firstChild.click()}")
            for _ in range(60):
                if await pg.evaluate("()=>!!route&&$('rinfo').textContent.indexOf('Trasa:')>=0"):break
                await pg.wait_for_timeout(250)
            A=(datetime.datetime.now()+datetime.timedelta(minutes=75)).replace(second=0,microsecond=0).strftime('%Y-%m-%dT%H:%M')
            await pg.evaluate("(v)=>{const m=$('more');m.open=true;const e=$('arrBy');e.value=v;e.dispatchEvent(new Event('change',{bubbles:true}))}",A)
            for _ in range(60):
                if await pg.evaluate("()=>$('rinfo').textContent.startsWith('Wyjedź o ')"):break
                await pg.wait_for_timeout(250)
            await pg.evaluate("()=>{$('arrBy').scrollIntoView({block:'center'})}");await pg.wait_for_timeout(400)
            await pg.screenshot(path=f'/tmp/shots/v471_more_{"n" if night else "d"}.png')
            await pg.evaluate("()=>{$('rinfo').scrollIntoView({block:'center'})}");await pg.wait_for_timeout(400)
            await pg.screenshot(path=f'/tmp/shots/v471_info_{"n" if night else "d"}.png')
            print(night,[l for l in logs if 'pageerror' in l][:2]);await b.close()
asyncio.run(main())
