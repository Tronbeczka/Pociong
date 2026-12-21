# Wersja 312: „jedź do domu” – gdy trasy nie udało się wyznaczyć: „Nie udało się wyznaczyć trasy.” (dotąd cisza);
# (wersja 323) pisownia z rozpoznawania mowy na ekranie – sprawdzane bez względu na wielkość liter
# „jedź do …” – „Trasa do: …” tylko po wyznaczeniu trasy; błąd wyszukiwania – „Nie udało się wyszukać miejsca. Sprawdź połączenie z internetem.”
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v312.html');VER=os.environ.get('VER','wersja 312')
async def photon(route):
    await route.fulfill(status=200,content_type='application/json',body=json.dumps({'features':[{'type':'Feature','geometry':{'type':'Point','coordinates':[17.0195,51.0945]},'properties':{'name':'Sky Tower','city':'Wrocław'}}]}))
async def ask(pg,txt,cond="()=>window.__sp.length>=2",ms=15000):
    await pg.evaluate("()=>{window.__sp=[]}")
    await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt)
    for _ in range(ms//250):
        if await pg.evaluate(cond):break
        await pg.wait_for_timeout(250)
    await pg.wait_for_timeout(300)
    return await pg.evaluate("()=>window.__sp.slice()")
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://photon.komoot.io/api/**',photon)])
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{const o=speak;speak=function(x){(window.__sp=window.__sp||[]).push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        await pg.evaluate("()=>{places.home={label:'Dom, Wrocław',lat:51.12,lon:17.05};window.__fr=fetchRoute;fetchRoute=()=>Promise.reject(new Error('HTTP 503'))}")
        sp=await ask(pg,'jedź do domu')
        t('„jedź do domu”, serwer tras niedostępny: „Prowadzę do domu” i „Nie udało się wyznaczyć trasy.” (dotąd cisza)',sp==['Prowadzę do domu','Nie udało się wyznaczyć trasy.'],sp)
        sp=await ask(pg,'jedź do Sky Tower')
        t('„jedź do Sky Tower”, serwer tras niedostępny: „Nie udało się wyznaczyć trasy.” (dotąd „Trasa do: Sky Tower”)',[x.lower() for x in sp[:1]]+sp[1:]==['szukam: sky tower','Nie udało się wyznaczyć trasy.'],sp)
        t('… brak trasy',not await pg.evaluate("()=>!!route"))
        await pg.evaluate("()=>{fetchRoute=window.__fr}")
        sp=await ask(pg,'jedź do Sky Tower')
        ok=await pg.evaluate("()=>!!route&&!!endPt&&dist(endPt.lat,endPt.lon,51.0945,17.0195)<300")
        t('„jedź do Sky Tower”: „Trasa do: Sky Tower” i trasa wyznaczona',[x.lower() for x in sp[:1]]+sp[1:]==['szukam: sky tower','Trasa do: Sky Tower'] and ok,(sp,ok))
        await pg.evaluate("()=>{window.__gc=geocode;geocode=()=>Promise.reject(new Error('Failed to fetch'))}")
        sp=await ask(pg,'jedź do Opola')
        t('błąd wyszukiwania: „Nie udało się wyszukać miejsca. Sprawdź połączenie z internetem.”',[x.lower() for x in sp[:1]]+sp[1:]==['szukam: opola','Nie udało się wyszukać miejsca. Sprawdź połączenie z internetem.'],sp)
        await pg.evaluate("()=>{geocode=window.__gc}")
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
