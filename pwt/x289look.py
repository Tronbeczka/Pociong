# zrzuty karty „Gdzie jestem” i przycisku w panelu zgłoszeń – dzień i noc
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];OUT=sys.argv[2];os.makedirs(OUT,exist_ok=True)
async def photon(route):
    await route.fulfill(status=200,content_type='application/json',body=json.dumps({'features':[{'properties':{'street':'Świętej Katarzyny','housenumber':'5','city':'Wrocław'}}]}))
async def main():
    async with async_playwright() as p:
        for night in (False,True):
            b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,night=night,ls={'wxMap':'false','xhint':'true'},routes=[('https://photon.komoot.io/reverse**',photon)])
            await goto(pg,51.1079,17.0385,hd=30,speed=10,zoom=1,tilt=50,wait=600)
            await fix(pg,51.1079,17.0385,30,10,acc=7)
            await pg.evaluate("()=>$('repfab').click()");await pg.wait_for_timeout(500)
            await pg.screenshot(path=f'{OUT}/rep_{"n" if night else "d"}.png')
            await pg.evaluate("()=>$('repSos').click()");await pg.wait_for_timeout(1500)
            await pg.screenshot(path=f'{OUT}/where_{"n" if night else "d"}.png')
            await b.close()
asyncio.run(main())
