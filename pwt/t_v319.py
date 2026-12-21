# Wersja 319: „jak dojechać do …”, „chcę wrócić do domu”, „wyznacz trasę do …”, „pokaż drogę do …”, „wracamy do domu” – jak „jedź do …” (dotąd „Nie rozumiem”)
# (wersja 323) pisownia z rozpoznawania mowy na ekranie – sprawdzane bez względu na wielkość liter
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v319.html');VER=os.environ.get('VER','wersja 319')
async def photon(route):
    await route.fulfill(status=200,content_type='application/json',body=json.dumps({'features':[{'type':'Feature','geometry':{'type':'Point','coordinates':[17.0195,51.0945]},'properties':{'name':'Sky Tower','city':'Wrocław'}}]}))
async def ask(pg,txt,n=1,ms=15000):
    await pg.evaluate("()=>{window.__sp=[]}")
    await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt)
    for _ in range(ms//250):
        if await pg.evaluate("(n)=>window.__sp.length>=n",n):break
        await pg.wait_for_timeout(250)
    await pg.wait_for_timeout(300)
    return await pg.evaluate("()=>window.__sp.slice()")
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://photon.komoot.io/api/**',photon)])
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{const o=speak;speak=function(x){(window.__sp=window.__sp||[]).push(x);return o.apply(this,arguments)};localStorage.setItem('park',JSON.stringify({lat:51.109,lon:17.04,t:Date.now()}));places.home={label:'Dom, Wrocław',lat:51.12,lon:17.05}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        sp=await ask(pg,'jak dojechać do auta')
        t('„jak dojechać do auta”: zaparkowane auto',sp==['Pokazuję zaparkowane auto'] and await pg.evaluate("()=>!!window.browse"),sp)
        await pg.evaluate("()=>$('brwBack').click()");await pg.wait_for_timeout(600)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        for ph in ('jak dojechać do domu','chcę wrócić do domu','wracamy do domu'):
            sp=await ask(pg,ph,2)
            t('„'+ph+'”: „Prowadzę do domu”, „Trasa do domu gotowa”',sp==['Prowadzę do domu','Trasa do domu gotowa'],sp)
        for ph in ('pokaż drogę do Sky Tower','wyznacz trasę do Sky Tower'):
            sp=await ask(pg,ph,2)
            ok=await pg.evaluate("()=>!!route&&!!endPt&&dist(endPt.lat,endPt.lon,51.0945,17.0195)<300")
            t('„'+ph+'”: „Trasa do: Sky Tower”',[x.lower() for x in sp[:1]]+sp[1:]==['szukam: sky tower','Trasa do: Sky Tower'] and ok,(sp,ok))
        sp=await ask(pg,'pokaż całą trasę')
        t('„pokaż całą trasę” – nadal widok trasy (nie szukanie miejsca)',sp==['Pokazuję całą trasę'],sp)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
