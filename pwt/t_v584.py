# Wersja 584: słaby sygnał GPS – odczyty przychodzą, ale są zbyt niedokładne (±250 m, odrzucane): komunikat „📡 Słaby sygnał GPS” na początku
# szacowania, napis „słaby sygnał GPS – pozycja szacowana”,
# po zakończeniu szacowania „słaby sygnał GPS (±250 m)”, osobne wyjaśnienie, w HUD „słaby sygnał GPS”; gdy odczyty ustają – „brak sygnału GPS…”
# jak w 575; dobry odczyt – bez napisu.
import asyncio,sys,os,math,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v584.html');VER=os.environ.get('VER','wersja 584')
INF="()=>{infoRefresh();const e=$('info');return {tx:e.style.display==='none'?'':e.textContent,w:e.classList.contains('warn'),dr:drOn}}"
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
        for i in range(5):
            la,lo,hh=at(d);await fix(pg,la,lo,hh,12);d+=12;await pg.wait_for_timeout(1000)
        g0=await pg.evaluate("()=>{window.__toasts=[];const o=evToast;evToast=function(a){window.__toasts.push(a);return o.apply(this,arguments)};return gpsAt}")
        # odczyty co sekundę, ale z dokładnością ±250 m (odrzucane przez minutę od ostatniego dobrego)
        for i in range(17):
            la,lo,hh=at(d+12*i);await fix(pg,la+0.0004,lo,hh,12,250);await pg.wait_for_timeout(1000)
        r=await pg.evaluate(INF)
        t('niedokładne odczyty są odrzucane (kontrola: czas ostatniego przyjętego odczytu bez zmian)',await pg.evaluate("(g)=>gpsAt===g",g0))
        t('słaby sygnał w czasie szacowania pozycji: „słaby sygnał GPS – pozycja szacowana” jako ostrzeżenie',r['tx'].startswith('słaby sygnał GPS – pozycja szacowana') and r['w'] and r['dr'],r)
        ts=await pg.evaluate("()=>window.__toasts.slice()")
        t('komunikat na początku szacowania: „📡 Słaby sygnał GPS”',ts.count('📡 Słaby sygnał GPS')==1 and '📡 Brak sygnału GPS' not in ts,ts)
        await pg.evaluate("()=>{window.__dlg=null;dlg=function(a){window.__dlg=a;return Promise.resolve(false)};infoExplain()}");await pg.wait_for_timeout(300)
        dd=await pg.evaluate("()=>window.__dlg&&window.__dlg.text")
        t('wyjaśnienie słabego sygnału (pozycja bardzo niedokładna, aplikacja jej nie używa)',bool(dd) and dd.startswith('Telefon podaje pozycję, ale bardzo niedokładną') and 'Telefon od kilkunastu sekund nie podaje pozycji' not in dd,(dd or '')[:200])
        # po zakończeniu szacowania – z dokładnością odczytu
        await pg.evaluate("()=>{dr=null;drOn=false}")
        la,lo,hh=at(d+300);await fix(pg,la+0.0004,lo,hh,12,250)
        r=await pg.evaluate(INF)
        t('bez szacowania: „słaby sygnał GPS (±250 m)”',r['tx'].startswith('słaby sygnał GPS (±250 m)') and r['w'],r)
        await pg.evaluate("()=>$('hudBtn').onclick()");await pg.wait_for_timeout(500)
        h=await pg.evaluate("()=>$('hudTrip').textContent")
        t('HUD: „słaby sygnał GPS · …”',h.startswith('słaby sygnał GPS · '),h)
        await pg.evaluate("()=>$('hudX').click()")
        # odczyty ustają – brak sygnału
        await pg.wait_for_timeout(5600)
        r=await pg.evaluate(INF)
        t('odczyty ustały: „brak sygnału GPS od … s” (jak w 575)',r['tx'].startswith('brak sygnału GPS od ') and r['tx'].split(' · ')[0].endswith(' s'),r)
        # dobry odczyt – bez napisu
        la,lo,hh=at(d+320);await fix(pg,la,lo,hh,12);await pg.wait_for_timeout(300)
        r=await pg.evaluate(INF)
        t('dobry odczyt – napis o GPS znika','GPS' not in r['tx'],r)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
