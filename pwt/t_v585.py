# Wersja 585: napis o utracie sygnału GPS – w wyjaśnieniu zdanie o „Spróbuj ponownie”, a przycisk uruchamia śledzenie pozycji od nowa (nowy odczyt
# przychodzi, napis znika); przy innym napisie (np. brak rozkładu) – śledzenie bez zmian.
import asyncio,sys,os,math,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v585.html');VER=os.environ.get('VER','wersja 585')
SPY="""()=>{const g=navigator.geolocation;window.__gw=[];const w0=g.watchPosition.bind(g),c0=g.clearWatch.bind(g);
  g.watchPosition=function(a,b,o){const id=w0(a,b,o);window.__gw.push(['w',id]);return id};g.clearWatch=function(id){window.__gw.push(['c',id]);return c0(id)};
  window.__dlg=null;dlg=function(a){window.__dlg=a;return Promise.resolve(true)}}"""
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true','hint104':'1'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=400)
        await plan(pg,51.0300,16.7700)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}window.__gpsLostTest=true}")
        co,_=osrm_route((51.1079,17.0385),(51.0300,16.7700));cum,at=poly(co)
        d=40
        for i in range(4):
            la,lo,hh=at(d);await fix(pg,la,lo,hh,12);d+=12;await pg.wait_for_timeout(700)
        await pg.evaluate(SPY)
        # 1) napis bez GPS (rozkład niedostępny) – „Spróbuj ponownie” nie rusza śledzenia
        tx=await pg.evaluate("()=>{infoRefresh();return $('info').textContent}")
        await pg.evaluate("()=>infoExplain()");await pg.wait_for_timeout(500)
        g=await pg.evaluate("()=>window.__gw.slice()")
        t('napis bez GPS: „Spróbuj ponownie” – śledzenie pozycji bez zmian','GPS' not in tx and g==[],(tx,g))
        # 2) utrata sygnału – wyjaśnienie z ostatnim zdaniem, „Spróbuj ponownie” – śledzenie od nowa
        cur=await pg.evaluate("()=>[gpsOk.lat,gpsOk.lon]")
        await pg.context.set_geolocation({'latitude':cur[0],'longitude':cur[1],'accuracy':5})   # nowe śledzenie poda pozycję auta (a nie miejsce startu testu)
        await pg.wait_for_timeout(800)   # (obecne śledzenie dostaje tę pozycję od razu – dopiero potem symulowana utrata sygnału; odczyt bez prędkości = postój, więc prędkość jazdy wpisujemy)
        w0=await pg.evaluate("()=>{gpsOk.speed=12;dr=null;drOn=false;gpsAt=Date.now()-40000;gpsRaw=null;infoRefresh();window.__t0=Date.now();return watchId}")
        tx=await pg.evaluate("()=>$('info').textContent")
        await pg.evaluate("()=>infoExplain()");await pg.wait_for_timeout(500)
        r=await pg.evaluate("()=>({g:window.__gw.slice(),id:watchId,d:window.__dlg&&window.__dlg.text})")
        t('napis „brak sygnału GPS…”: w wyjaśnieniu „„Spróbuj ponownie” uruchamia śledzenie pozycji od nowa.”',tx.startswith('brak sygnału GPS') and bool(r['d']) and '„Spróbuj ponownie” uruchamia śledzenie pozycji od nowa.' in r['d'],(tx,(r['d'] or '')[:400]))
        t('„Spróbuj ponownie”: stare śledzenie zatrzymane, nowe uruchomione',r['g'][:1]==[['c',w0]] and len([x for x in r['g'] if x[0]=='w'])==1 and r['id']!=w0,r['g'])
        await pg.wait_for_timeout(1500)
        r2=await pg.evaluate("()=>({nw:gpsAt>window.__t0,tx:(infoRefresh(),$('info').textContent)})")
        t('nowe śledzenie podaje odczyt – napis o GPS znika',r2['nw'] and 'GPS' not in r2['tx'],r2)
        # 3) słaby sygnał – to samo zdanie w wyjaśnieniu i ponowne uruchomienie
        await pg.evaluate("()=>{window.__gw.length=0;gpsOk.speed=12;dr=null;drOn=false;gpsAt=Date.now()-40000;gpsRaw={t:Date.now(),acc:300};infoRefresh()}")
        tx=await pg.evaluate("()=>$('info').textContent")
        await pg.evaluate("()=>infoExplain()");await pg.wait_for_timeout(500)
        r=await pg.evaluate("()=>({g:window.__gw.slice(),d:window.__dlg&&window.__dlg.text})")
        t('napis „słaby sygnał GPS…”: zdanie o „Spróbuj ponownie” i śledzenie od nowa',tx.startswith('słaby sygnał GPS') and '„Spróbuj ponownie” uruchamia śledzenie pozycji od nowa.' in (r['d'] or '') and len([x for x in r['g'] if x[0]=='w'])==1,(tx,r['g']))
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
