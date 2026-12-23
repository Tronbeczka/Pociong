# zrzuty (wersje 453–457): planer – lista przejazdów z godzinami i „możliwym pociągiem”, dzień i noc, 390 i 320 px; tablica przejazdu z „Będziesz tu …”
import asyncio,sys,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];TAG=sys.argv[2] if len(sys.argv)>2 else 'v457'
STUB="""()=>{xStaticRoute=async P=>{const at=f=>P[Math.min(P.length-1,Math.floor(P.length*f))],a=at(.7),b=at(.2),c=at(.45);
  return {elements:[{type:'node',id:9101,lat:a[0],lon:a[1],tags:{railway:'level_crossing','crossing:barrier':'no','crossing:light':'no'}},
    {type:'node',id:9102,lat:b[0],lon:b[1],tags:{railway:'level_crossing','crossing:barrier':'full',tracks:'2'}},
    {type:'node',id:9103,lat:c[0],lon:c[1],tags:{railway:'level_crossing','crossing:light':'yes'}}],full:true}};
  gtfs=[];xDepartures=c=>{const R=route;if(!R||!R.pts)return [];const m=projRoute(R,c.lat,c.lon,0,R.pts.length-2),eta=nowT()+Math.max(0,routeT(R,m.along)-routeT(R,R.along||0));
    return [{t:eta+(c.id===9103?25:700),late:c.id===9103?4:0,name:'IC 6101 → Kraków Główny',live:true,along:null,sp:null},{t:eta+1900,late:0,name:'KD 66100 → Legnica',live:false,along:null,sp:null}]}}"""
async def main():
    async with async_playwright() as p:
        for night in (False,True):
            for w in (390,320):
                b,pg,logs=await launch(p,w=w,h=780,dpr=2,lat=51.1079,lon=17.0385,app=APP,night=night,ls={'wxMap':'false','xhint':'true','xoff84':'1'})
                await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
                await pg.evaluate(STUB)
                await pg.evaluate("()=>{showPlanner();showSug([{title:'Kąty Wrocławskie',sub:'Rynek',label:'Kąty Wrocławskie, Rynek',lat:51.03,lon:16.77}],'to');$('sug').firstChild.click()}")
                for _ in range(80):
                    if await pg.evaluate("()=>!!route&&!rerouting&&!!$('rxDet')&&$('rxList').querySelectorAll('.tw').length>0"):break
                    await pg.wait_for_timeout(250)
                await pg.evaluate("()=>{$('rxDet').open=true;$('rxDet').scrollIntoView({block:'center'})}");await pg.wait_for_timeout(500)
                k=f'{TAG}_{w}_{"n" if night else "d"}'
                await pg.screenshot(path=f'/tmp/shots/{k}_list.png')
                await pg.evaluate("()=>{$('rxList').querySelectorAll('.rxr')[1].click()}");await pg.wait_for_timeout(600)
                await pg.screenshot(path=f'/tmp/shots/{k}_board.png')
                print(k,[l for l in logs if 'pageerror' in l][:2]);await b.close()
asyncio.run(main())
