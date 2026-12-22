# przegląd na tablecie (wersja 390): mapa, planer, ustawienia, wyszukiwarka, zgłoszenia, trasa – 1024×768 i 768×1024
import asyncio,sys,json,time
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];TAG=sys.argv[2] if len(sys.argv)>2 else 'tab'
FAV=[{'title':'Galeria Dominikańska','lat':51.108,'lon':17.04,'label':'Galeria Dominikańska'}]
REC=[{'label':'Rynek 1, Wrocław','lat':51.1100,'lon':17.0320},{'label':'Sky Tower, Powstańców Śląskich 95, Wrocław','lat':51.0945,'lon':17.0190}]
async def main():
    async with async_playwright() as p:
        for (w,h) in ((1024,768),(768,1024)):
            b,pg,logs=await launch(p,w=w,h=h,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','favs':json.dumps(FAV),'places':json.dumps({'home':None,'work':None,'recent':REC})})
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=2.4,tilt=50,wait=800)
            await pg.screenshot(path=f'/tmp/shots/{TAG}_{w}_map.png')
            await pg.click('#srchfab');await pg.wait_for_timeout(500);await pg.evaluate("()=>document.activeElement.blur()")
            await pg.screenshot(path=f'/tmp/shots/{TAG}_{w}_srch.png');await pg.evaluate("()=>$('srchX').click()")
            await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(500)
            await pg.screenshot(path=f'/tmp/shots/{TAG}_{w}_plan.png');await pg.evaluate("()=>$('pickx').click()")
            await pg.evaluate("()=>{openSettings()}");await pg.wait_for_timeout(600)
            await pg.screenshot(path=f'/tmp/shots/{TAG}_{w}_set.png');await pg.evaluate("()=>closeSettings()")
            await pg.wait_for_timeout(400)
            await pg.click('#repfab');await pg.wait_for_timeout(600)
            await pg.screenshot(path=f'/tmp/shots/{TAG}_{w}_rep.png');await pg.evaluate("()=>$('repCancel').click()")
            await plan(pg,51.03,16.77)
            await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000)
            await pg.evaluate("()=>{$('pick').style.display='none'}")
            for k in range(3):
                await fix(pg,51.1079+k*0.0001,17.0385,30,12);await pg.wait_for_timeout(400)
            await settle(pg,800)
            await pg.screenshot(path=f'/tmp/shots/{TAG}_{w}_drive.png')
            print(w,h,logs[:3])
            await b.close()
asyncio.run(main())
