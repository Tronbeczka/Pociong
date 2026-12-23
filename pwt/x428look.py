# zrzuty: planer z listą przejazdów na trasie (wersja 428), dzień i noc; tablica przejazdu po dotknięciu
import asyncio,sys,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];TAG=sys.argv[2] if len(sys.argv)>2 else 'v428'
STUB="""()=>{xStaticRoute=async P=>{const at=f=>P[Math.min(P.length-1,Math.floor(P.length*f))],a=at(.7),b=at(.2),c=at(.45);
  return {elements:[{type:'node',id:9101,lat:a[0],lon:a[1],tags:{railway:'level_crossing','crossing:barrier':'no','crossing:light':'no'}},
    {type:'node',id:9102,lat:b[0],lon:b[1],tags:{railway:'level_crossing','crossing:barrier':'full',tracks:'2'}},
    {type:'node',id:9103,lat:c[0],lon:c[1],tags:{railway:'level_crossing','crossing:light':'yes'}}],full:true}}}"""
async def main():
    async with async_playwright() as p:
        for night in (False,True):
            b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,night=night,ls={'wxMap':'false','xhint':'true','xoff84':'1','opts':json.dumps({'mw':True,'x':True})})
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
            await pg.evaluate(STUB)
            await pg.evaluate("()=>{showPlanner();showSug([{title:'Kąty Wrocławskie',sub:'Rynek',label:'Kąty Wrocławskie, Rynek',lat:51.03,lon:16.77}],'to');$('sug').firstChild.click()}")
            for _ in range(80):
                if await pg.evaluate("()=>!!route&&!rerouting&&!!$('rxDet')"):break
                await pg.wait_for_timeout(250)
            await pg.evaluate("()=>{$('rxDet').open=true;$('rxDet').scrollIntoView({block:'center'})}");await pg.wait_for_timeout(500)
            await pg.screenshot(path=f'/tmp/shots/{TAG}_list_{"n" if night else "d"}.png')
            await pg.evaluate("()=>{$('more').scrollIntoView({block:'center'})}");await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'/tmp/shots/{TAG}_more_{"n" if night else "d"}.png')
            print(night,logs[:2]);await b.close()
asyncio.run(main())
