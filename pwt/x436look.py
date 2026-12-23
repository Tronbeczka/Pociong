import asyncio,sys,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1];TAG=sys.argv[2] if len(sys.argv)>2 else 'v436'
PL={'home':{'label':'Kasztanowa 5, Wrocław','lat':51.12,'lon':17.0},'work':{'label':'Legnicka 10, Wrocław','lat':51.115,'lon':16.99},'recent':[{'label':'Sky Tower, Powstańców Śląskich 95, Wrocław','lat':51.0945,'lon':17.019}]}
FAV=[{'title':'Siłownia','sub':'','label':'Rynek, Oława','lat':50.94,'lon':17.29}]
async def main():
    async with async_playwright() as p:
        for night in (False,True):
            b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,night=night,ls={'wxMap':'false','xhint':'true','places':json.dumps(PL),'favs':json.dumps(FAV)})
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
            await pg.click('#srchfab');await pg.wait_for_timeout(700)
            await pg.screenshot(path=f'/tmp/shots/{TAG}_{"n" if night else "d"}.png')
            print(night,logs[:2]);await b.close()
asyncio.run(main())
