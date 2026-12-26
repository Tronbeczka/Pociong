# Wersja 575: utrata sygnału GPS w czasie jazdy po trasie – napis u góry (ostrzeżenie): po 15 s bez odczytu „brak sygnału GPS – pozycja szacowana”
# (w czasie szacowania pozycji), potem „brak sygnału GPS od N s / N min”; po dotknięciu – wyjaśnienie; znika po pierwszym odczycie. Bez napisu:
# przed upływem 15 s, na postoju, w podglądzie trasy, tuż po powrocie do aplikacji (15 s na odczyt) i w testach bez włączonej flagi.
import asyncio,sys,os,math,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v575.html');VER=os.environ.get('VER','wersja 575')
INF="()=>{infoRefresh();const e=$('info');return {tx:e.style.display==='none'?'':e.textContent,w:e.classList.contains('warn')}}"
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
        # jazda 12 m/s: odczyt co sekundę (czas rzeczywisty), potem cisza – jak w tunelu
        d=40
        for i in range(6):
            la,lo,hh=at(d);await fix(pg,la,lo,hh,12);d+=12;await pg.wait_for_timeout(1000)
        q=await pg.evaluate("()=>({nav:!!nav,sp:gpsOk&&gpsOk.speed,off:route.off})")
        t('jazda po trasie (kontrola): prowadzenie, prędkość z odczytów',q['nav'] and q['sp']>=10 and q['off']<30,q)
        await pg.wait_for_timeout(8000)
        r=await pg.evaluate(INF)
        t('8 s bez odczytu – jeszcze bez napisu o GPS (szacowanie pozycji trwa)','GPS' not in r['tx'] and await pg.evaluate("()=>drOn"),r)
        await pg.wait_for_timeout(8500)
        r=await pg.evaluate(INF)
        t('ok. 16 s bez odczytu – „brak sygnału GPS – pozycja szacowana” na początku napisu, jako ostrzeżenie',r['tx'].startswith('brak sygnału GPS – pozycja szacowana') and r['w'],r)
        await pg.evaluate("()=>{window.__dlg=null;dlg=function(a){window.__dlg=a;return Promise.resolve(false)};infoExplain()}");await pg.wait_for_timeout(300)
        dd=await pg.evaluate("()=>window.__dlg&&window.__dlg.text")
        t('po dotknięciu – wyjaśnienie (tunel, szacowanie pozycji, ostrzeżenia mogą się spóźniać)',bool(dd) and dd.startswith('Telefon od kilkunastu sekund nie podaje pozycji z GPS') and 'szacuje pozycję na trasie' in dd and 'ostrzeżenia mogą się spóźniać' in dd,(dd or '')[:200])
        # po zakończeniu szacowania (ok. 100 s) – ile czasu bez sygnału
        r1=await pg.evaluate("()=>{dr=null;drOn=false;gpsAt=Date.now()-40000;return ("+INF+")()}")
        r2=await pg.evaluate("()=>{gpsAt=Date.now()-130000;return ("+INF+")()}")
        t('bez szacowania: „brak sygnału GPS od 40 s”, potem „od 2 min”',r1['tx'].startswith('brak sygnału GPS od 40 s') and r2['tx'].startswith('brak sygnału GPS od 2 min') and r1['w'] and r2['w'],(r1,r2))
        # na postoju telefon może nie podawać odczytów – bez napisu
        r3=await pg.evaluate("()=>{gpsOk.speed=0;return ("+INF+")()}")
        r4=await pg.evaluate("()=>{gpsOk.speed=12;return ("+INF+")()}")
        t('ostatni odczyt na postoju – bez napisu (kontrola: w ruchu jest)','GPS' not in r3['tx'] and r4['tx'].startswith('brak sygnału GPS'),(r3,r4))
        # podgląd trasy – bez napisu
        r5=await pg.evaluate("()=>{window.preview=true;const r=("+INF+")();window.preview=false;return r}")
        t('podgląd trasy – bez napisu','GPS' not in r5['tx'],r5)
        # powrót do aplikacji – 15 s na pierwszy odczyt
        r6=await pg.evaluate("()=>{Object.defineProperty(document,'hidden',{configurable:true,get:()=>false});document.dispatchEvent(new Event('visibilitychange'));return ("+INF+")()}")
        r7=await pg.evaluate("()=>{gpsVisAt=Date.now()-16000;return ("+INF+")()}")
        t('tuż po powrocie do aplikacji – bez napisu, po 15 s – znowu','GPS' not in r6['tx'] and r7['tx'].startswith('brak sygnału GPS'),(r6,r7))
        # testy bez flagi (pozycja podawana ręcznie) – bez napisu
        r8=await pg.evaluate("()=>{window.__gpsLostTest=false;const r=("+INF+")();window.__gpsLostTest=true;return r}")
        t('w testach bez flagi – bez napisu (przerwy między odczytami testu)','GPS' not in r8['tx'],r8)
        # sygnał wraca – napis znika
        la,lo,hh=at(d+200);await fix(pg,la,lo,hh,12);await pg.wait_for_timeout(300)
        r9=await pg.evaluate(INF)
        t('odczyt GPS – napis o GPS znika','GPS' not in r9['tx'],r9)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
