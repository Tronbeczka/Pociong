# zrzuty (wersje 437–446): etykiety tras z liczbą przejazdów na mapie, historia przejazdów, „Historia i dane” w ustawieniach
import asyncio,sys,json,time
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];TAG=sys.argv[2] if len(sys.argv)>2 else 'v447'
STUB="""()=>{xStaticRoute=async P=>{const k=P.length%3+1,at=f=>P[Math.min(P.length-1,Math.floor(P.length*f))];
  return {elements:Array.from({length:k},(_,i)=>{const a=at(.2+i*.2);return {type:'node',id:9400+P.length*10+i,lat:a[0],lon:a[1],tags:{railway:'level_crossing','crossing:barrier':i?'no':'full'}}}),full:true}}}"""
now=int(time.time()*1000)
H=[{'t':now-3600000,'to':'Kąty Wrocławskie, Rynek','km':25.9,'min':23,'est':21,'x':3,'xw':240,'lat':51.03,'lon':16.77},{'t':now-2*86400000,'to':'Rynek','km':2.1,'min':8,'est':7}]
async def main():
    async with async_playwright() as p:
        for night in (False,True):
            b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,night=night,ls={'wxMap':'false','xhint':'true','hist':json.dumps(H)})
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
            await pg.evaluate(STUB)
            await pg.evaluate("()=>{showPlanner();showSug([{title:'Kąty Wrocławskie',sub:'Rynek',label:'Kąty Wrocławskie, Rynek',lat:51.03,lon:16.77}],'to');$('sug').firstChild.click()}")
            for _ in range(80):
                if await pg.evaluate("()=>!!route&&(planRoute.alts||[]).length>=2&&planRoute.alts.every(r=>Array.isArray(r.xsN))"):break
                await pg.wait_for_timeout(250)
            await pg.click('#pkMap');await pg.wait_for_timeout(2200)
            await pg.screenshot(path=f'/tmp/shots/{TAG}_map_{"n" if night else "d"}.png')
            await pg.click('#pkMapBack');await pg.wait_for_timeout(300);await pg.evaluate("()=>{$('pickx').click()}");await pg.wait_for_timeout(300)
            await pg.evaluate("()=>$('hist').click()");await pg.wait_for_timeout(400)
            await pg.screenshot(path=f'/tmp/shots/{TAG}_hist_{"n" if night else "d"}.png')
            await pg.evaluate("()=>{$('histbox').style.display='none';openSettings();setCat('data')}");await pg.wait_for_timeout(600)
            await pg.evaluate("()=>{$('bkIn').scrollIntoView({block:'center'})}");await pg.wait_for_timeout(300)
            await pg.screenshot(path=f'/tmp/shots/{TAG}_set_{"n" if night else "d"}.png')
            print(night,logs[:2]);await b.close()
asyncio.run(main())
