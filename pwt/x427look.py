# zrzuty: lista ulubionych z ołówkiem i okno zmiany nazwy (wersja 427), dzień i noc
import asyncio,sys,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];TAG=sys.argv[2] if len(sys.argv)>2 else 'v427'
FAV=[{'title':'Kasztanowa 5','sub':'','label':'Kasztanowa 5, Wrocław','lat':51.12,'lon':17.0},{'title':'Siłownia','sub':'','label':'Legnicka 10, Wrocław','lat':50.94,'lon':17.29}]
async def main():
    async with async_playwright() as p:
        for night in (False,True):
            b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,night=night,ls={'wxMap':'false','xhint':'true','favs':json.dumps(FAV)})
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
            await pg.click('#srchfab');await pg.wait_for_timeout(600)
            await pg.screenshot(path=f'/tmp/shots/{TAG}_fav_{"n" if night else "d"}.png')
            await pg.evaluate("()=>$('srchFavs').querySelector('button.fe').click()");await pg.wait_for_timeout(500)
            await pg.screenshot(path=f'/tmp/shots/{TAG}_dlg_{"n" if night else "d"}.png')
            print(night,logs[:2]);await b.close()
asyncio.run(main())
