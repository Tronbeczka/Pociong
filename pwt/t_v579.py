# Wersja 579: po powrocie do aplikacji (z tła) – gdy przez 10 s nie przyjdzie odczyt GPS, śledzenie pozycji startuje od nowa (te same ustawienia
# i obsługa błędów co przy starcie; nowy odczyt przychodzi); gdy odczyt przyjdzie wcześniej, gdy aplikacja znowu zniknie w tle przed upływem 10 s
# albo w testach bez flagi – bez zmian.
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v579.html');VER=os.environ.get('VER','wersja 579')
SPY="""()=>{const g=navigator.geolocation;window.__gw=[];const w0=g.watchPosition.bind(g),c0=g.clearWatch.bind(g);
  g.watchPosition=function(a,b,o){const id=w0(a,b,o);window.__gw.push(['w',id,typeof b==='function',o||null]);return id};
  g.clearWatch=function(id){window.__gw.push(['c',id]);return c0(id)};
  let H=false;Object.defineProperty(document,'hidden',{configurable:true,get:()=>H});Object.defineProperty(document,'visibilityState',{configurable:true,get:()=>H?'hidden':'visible'});
  window.__setH=v=>{H=v;document.dispatchEvent(new Event('visibilitychange'))};window.__gpsRewatchTest=true}"""
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true','hint104':'1'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=400)
        w0=await pg.evaluate("()=>watchId")
        t('śledzenie GPS działa od startu (kontrola)',w0 is not None,w0)
        await pg.evaluate(SPY)
        # A) powrót do aplikacji, brak odczytu przez 10 s – śledzenie od nowa
        await pg.evaluate("()=>{__setH(true)}");await pg.wait_for_timeout(400)
        t0=await pg.evaluate("()=>{__setH(false);return Date.now()}")
        await pg.wait_for_timeout(8500)
        g=await pg.evaluate("()=>window.__gw.slice()")
        t('8,5 s po powrocie bez odczytu – jeszcze bez zmian',g==[],g)
        await pg.wait_for_timeout(2300)
        r=await pg.evaluate("()=>({g:window.__gw.slice(),id:watchId,bb:(typeof BB!=='undefined'?BB.e.filter(x=>x.k==='gps').map(x=>x.x):[])})")
        g=r['g'];ws=[x for x in g if x[0]=='w']
        t('po 10 s bez odczytu: stare śledzenie zatrzymane, nowe uruchomione (z obsługą błędów)',len(g)==2 and g[0]==['c',w0] and len(ws)==1 and ws[0][2] and r['id']==ws[0][1] and r['id']!=w0,r)
        o=ws[0][3] if ws else None
        t('te same ustawienia co przy starcie (dokładny odczyt, maximumAge 1 s, timeout 20 s)',o=={'enableHighAccuracy':True,'maximumAge':1000,'timeout':20000},o)
        t('wpis w dzienniku jazdy',any('śledzenie pozycji od nowa' in x for x in r['bb']),r['bb'])
        await pg.wait_for_timeout(1500)
        ga=await pg.evaluate("(t0)=>gpsAt>t0",t0)
        t('nowe śledzenie podaje odczyty (pozycja przyszła)',ga)
        # B) odczyt przychodzi po 2 s – bez zmian
        await pg.evaluate("()=>{window.__gw.length=0;__setH(true)}");await pg.wait_for_timeout(300)
        await pg.evaluate("()=>{__setH(false)}");await pg.wait_for_timeout(2000)
        await fix(pg,51.1079,17.0385,30,0)
        await pg.wait_for_timeout(9500)
        g=await pg.evaluate("()=>window.__gw.slice()")
        t('odczyt w ciągu 10 s po powrocie – śledzenie bez zmian',g==[],g)
        # C) aplikacja znowu w tle po 3 s – bez zmian (także po upływie 10 s)
        await pg.evaluate("()=>{__setH(true)}");await pg.wait_for_timeout(300)
        await pg.evaluate("()=>{__setH(false)}");await pg.wait_for_timeout(3000)
        await pg.evaluate("()=>{__setH(true)}");await pg.wait_for_timeout(8500)
        g=await pg.evaluate("()=>window.__gw.slice()")
        t('aplikacja znowu w tle przed upływem 10 s – bez zmian',g==[],g)
        # D) testy bez flagi (pozycja podawana ręcznie) – bez zmian
        await pg.evaluate("()=>{window.__gpsRewatchTest=false;__setH(false)}");await pg.wait_for_timeout(10800)
        g=await pg.evaluate("()=>window.__gw.slice()")
        t('w testach bez flagi – bez zmian',g==[],g)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
