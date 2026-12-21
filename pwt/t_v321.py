# Wersja 321: błędy wyznaczania trasy po polsku – NoSegment: „start albo cel jest za daleko od drogi…”, NoRoute: „nie ma drogi dojazdu…”,
# HTTP 429: jak brak połączenia („… spróbuj za chwilę”); dotąd „serwer tras: HTTP 400”, „nie znaleziono trasy (NoRoute)”, „serwer tras: HTTP 429”
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v321.html');VER=os.environ.get('VER','wersja 321')
MODE={'m':'seg'}
async def osrm(route):
    m=MODE['m']
    if m=='seg':await route.fulfill(status=400,content_type='application/json',body=json.dumps({'code':'NoSegment','message':'Could not find a matching segment for any coordinate.'}))
    elif m=='noroute':await route.fulfill(status=200,content_type='application/json',body=json.dumps({'code':'NoRoute','message':'Impossible route between points'}))
    elif m=='429':await route.fulfill(status=429,content_type='text/plain',body='Too Many Requests')
    else:await route.fulfill(status=400,content_type='application/json',body=json.dumps({'code':'InvalidQuery'}))
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://router.project-osrm.org/**',osrm)])
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        async def tryplan(mode):
            MODE['m']=mode
            await pg.evaluate("()=>{$('rinfo').textContent=''}")
            await plan(pg,51.03,16.77)
            for _ in range(60):
                tx=await pg.evaluate("()=>$('rinfo').textContent")
                if tx.startswith('Błąd'):return tx
                await pg.wait_for_timeout(250)
            return await pg.evaluate("()=>$('rinfo').textContent")
        tx=await tryplan('seg')
        t('NoSegment: „Błąd: start albo cel jest za daleko od drogi – wybierz punkt bliżej ulicy” (dotąd „serwer tras: HTTP 400”)',tx=='Błąd: start albo cel jest za daleko od drogi – wybierz punkt bliżej ulicy',tx)
        tx=await tryplan('noroute')
        t('NoRoute: „Błąd: nie ma drogi dojazdu między tymi miejscami” (dotąd „nie znaleziono trasy (NoRoute)”)',tx=='Błąd: nie ma drogi dojazdu między tymi miejscami',tx)
        tx=await tryplan('429')
        t('HTTP 429: „Błąd: brak połączenia z internetem albo serwer nie odpowiada – spróbuj za chwilę”',tx=='Błąd: brak połączenia z internetem albo serwer nie odpowiada – spróbuj za chwilę',tx)
        tx=await tryplan('other')
        t('inny kod: „Błąd: serwer tras: HTTP 400” jak dotąd',tx=='Błąd: serwer tras: HTTP 400',tx)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
