# Wersja 323: pisownia z rozpoznawania mowy na ekranie i w szukaniu – „Szukam: Sky Tower” (dotąd „sky tower”), „Nie rozumiem „Zrób mi kawę””
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v323.html');VER=os.environ.get('VER','wersja 323')
Q=[]
async def photon(route):
    Q.append(route.request.url)
    await route.fulfill(status=200,content_type='application/json',body=json.dumps({'features':[{'type':'Feature','geometry':{'type':'Point','coordinates':[17.0195,51.0945]},'properties':{'name':'Sky Tower','city':'Wrocław'}}]}))
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'},routes=[('https://photon.komoot.io/api/**',photon)])
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{const o=speak;speak=function(x){(window.__sp=window.__sp||[]).push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        await pg.evaluate("()=>{window.__sp=[];window.voiceCmd('Jedź do Sky Tower')}")
        for _ in range(60):
            if await pg.evaluate("()=>window.__sp.length>=2"):break
            await pg.wait_for_timeout(250)
        sp=await pg.evaluate("()=>window.__sp.slice()")
        t('„Jedź do Sky Tower”: „Szukam: Sky Tower” (dotąd „sky tower”), potem „Trasa do: Sky Tower”',sp==['Szukam: Sky Tower','Trasa do: Sky Tower'],sp)
        t('… zapytanie o miejsce z pisownią z rozpoznawania (Sky%20Tower)',any('q=Sky%20Tower' in u for u in Q),Q[:2])
        r=await pg.evaluate("()=>{window.__sp=[];window.voiceCmd('Zrób mi kawę');return {t:$('micTo').textContent,sp:window.__sp.slice()}}")
        t('niezrozumiane: „Nie rozumiem „Zrób mi kawę”…” na ekranie, głos bez zmian',r['t']=='Nie rozumiem „Zrób mi kawę”. Powiedz na przykład „gdzie jestem” albo „pomoc”.' and r['sp']==['Nie rozumiem. Powiedz na przykład „gdzie jestem” albo „pomoc”.'],r)
        r=await pg.evaluate("()=>{window.__sp=[];window.voiceCmd('Pokaż Całą Trasę');return window.__sp.slice()}")
        t('rozpoznawanie poleceń bez względu na wielkość liter („Pokaż Całą Trasę”)',r==['Pokazuję całą trasę'],r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
