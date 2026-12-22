import asyncio,sys
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1]
async def main():
    async with async_playwright() as p:
        for night in (False,True):
            b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,night=night,ls={'wxMap':'false'})
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
            await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
            await pg.evaluate("(a)=>{for(const [k,v] of a){F[k].el.value=v;F[k].pt={lat:51.1,lon:17,label:v}}}",[['via','Rynek, Wrocław'],['to','Sky Tower, Wrocław']])
            await pg.click('#addvia');await pg.wait_for_timeout(200)
            await pg.evaluate("()=>{document.activeElement.blur()}")
            await pg.screenshot(path=f'/tmp/shots/v379_{"n" if night else "d"}.png')
            await b.close()
asyncio.run(main())
