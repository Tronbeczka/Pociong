# Wersja 232: zrzuty przycisków i kart na sztucznym zdjęciu lotniczym (aer.py) – przed/po; python3 x231.py APP TAG
import asyncio,sys,os,math,io,re
sys.path.insert(0,'/tmp/pwt')
from h import *
import aer
APP=sys.argv[1];TAG=sys.argv[2]
async def geo(route,req):
    u=req.url
    if 'HighResolution' in u:return await route.fulfill(status=404,body='')
    m=re.search(r'TILEMATRIX=EPSG:3857:(\d+)&TILEROW=(\d+)&TILECOL=(\d+)',u)
    if not m:return await route.fulfill(status=400,body='')
    z,y,x=map(int,m.groups())
    if z>=16:body=aer.tile(z,x,y)
    else:
        b=io.BytesIO();aer._noise().save(b,'JPEG',quality=80);body=b.getvalue()
    return await route.fulfill(status=200,content_type='image/jpeg',headers={'Cache-Control':'no-store'},body=body)
SHOW="""()=>{   // wszystkie karty naraz (do oceny wyglądu): karta pociągu, następny manewr, znak przy drodze, pasek danych z ostrzeżeniem, prędkość ponad limit
  const tc=$('tcard');if(tc){tc.style.display='flex';tc.className='near';const n=$('tname');if(n)n.textContent='IC 3504 Wrocław Gł. → Poznań';const d=$('tdist');if(d)d.textContent='1,2 km · za 1 min';const m=$('tmeta2');if(m)m.innerHTML='przejazd <b>ul. Kamienna</b> · opóźnienie 4 min'}
  const th=$('then');if(th){th.style.display='flex';th.textContent='potem w lewo'}
  const sg=$('sig');if(sg){sg.classList.add('on');sg.style.opacity='1';const t=$('sigt');if(t)t.textContent='Przejście dla pieszych'}
  const sp=$('speed');sp.classList.add('over');$('spd').textContent='58';
  const li=$('lim');li.style.display='flex';$('limv').textContent='50';
}"""
async def main():
    async with async_playwright() as p:
        la,lo,hd,tg=roadpos(51.10690,17.04720,('primary','secondary','tertiary'),False)
        for night in (False,True):
            b,pg,logs=await launch(p,lat=la,lon=lo,app=APP,ls={'ortoOn':'true','wxMap':'false'},night=night)
            await pg.context.route('https://mapy.geoportal.gov.pl/**',geo)
            await pg.reload(wait_until='load');await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
            await pg.evaluate("(n)=>{HR.mode=-1;if(night!==n){night=n;applyNight()}}",night)
            await goto(pg,la,lo,hd=hd,speed=0,zoom=2.4,tilt=0,wait=1000)
            if not night:
                await pg.wait_for_timeout(2500);await pg.screenshot(path=f'/tmp/shots/x232_{TAG}_2d.png')
            await plan(pg,51.104,17.0395);await pg.wait_for_timeout(5000)
            for k_ in range(4):await fix(pg,la,lo,hd,13);await pg.wait_for_timeout(500)
            await cam(pg,1.0,50);await pg.wait_for_timeout(3000)
            nm='night' if night else 'drive'
            await pg.screenshot(path=f'/tmp/shots/x232_{TAG}_{nm}.png')
            if not night:
                await pg.evaluate(SHOW);await pg.wait_for_timeout(800)
                await pg.screenshot(path=f'/tmp/shots/x232_{TAG}_cards.png')
            cls=await pg.evaluate("document.body.className")
            print(TAG,nm,'body:',cls,[l for l in logs if 'pageerror' in l][:3])
            await b.close()
asyncio.run(main())
