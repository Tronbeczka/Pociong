# zrzuty wyszukiwarki (wersja 385): ulubione, zaparkowane auto, ostatnie cele – dzień/noc, pion i poziom
import asyncio,sys,json,time
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];TAG=sys.argv[2] if len(sys.argv)>2 else 'v'
FAV=[{'title':'Galeria Dominikańska','lat':51.108,'lon':17.04,'label':'Galeria Dominikańska'},{'title':'Dom babci – Oława, Brzeska 12','lat':50.95,'lon':17.29,'label':'Dom babci'}]
REC=[{'label':'Rynek 1, Wrocław','lat':51.1100,'lon':17.0320},{'label':'Sky Tower, Powstańców Śląskich 95, Wrocław','lat':51.0945,'lon':17.0190},
     {'label':'Dworzec Główny, Wrocław','lat':51.0980,'lon':17.0360},{'label':'Hala Stulecia','lat':51.1070,'lon':17.0770}]
async def main():
    async with async_playwright() as p:
        for night in (False,True):
            for (w,h) in ((390,844),(844,390)):
                b,pg,logs=await launch(p,w=w,h=h,dpr=2,lat=51.1079,lon=17.0385,app=APP,night=night,ls={'wxMap':'false','xhint':'true','favs':json.dumps(FAV),'places':json.dumps({'home':None,'work':None,'recent':REC}),'park':json.dumps({'lat':51.1,'lon':17.03,'t':int(time.time()*1000)})})
                await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
                await pg.click('#srchfab');await pg.wait_for_timeout(500)
                await pg.evaluate("()=>document.activeElement.blur()")
                await pg.screenshot(path=f'/tmp/shots/{TAG}_srch_{"n" if night else "d"}_{w}.png')
                print(logs[:3])
                await b.close()
asyncio.run(main())
