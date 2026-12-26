# Wersja 580: przy utracie sygnału GPS w czasie jazdy (napis „brak sygnału GPS…”) auto jest szare i lekko przezroczyste (klasa gpslost, płynne
# przejście); po odczycie GPS wraca do zwykłego wyglądu; bez utraty sygnału i przed pierwszym odczytem – jak dotąd.
# (584: przy symulowanej utracie sygnału także bez ostatniego odczytu z telefonu – gpsRaw=null; inaczej świeży odczyt sprzed chwili oznaczałby słaby sygnał)
import asyncio,sys,os,math,json,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v580.html');VER=os.environ.get('VER','wersja 580')
CAR="()=>{infoRefresh();const c=$('carIcon'),s=getComputedStyle(c);return {cls:document.body.classList.contains('gpslost'),op:+s.opacity,f:s.filter,disp:s.display,tx:$('info').textContent}}"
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
        await pg.wait_for_timeout(700)
        r=await pg.evaluate(CAR)
        t('jazda z sygnałem GPS: auto w zwykłym wyglądzie',not r['cls'] and r['op']>0.99 and 'grayscale' not in r['f'] and r['disp']!='none',r)
        await pg.screenshot(path=f'/tmp/shots/t580_gps_{VER.split()[-1]}.png')
        # utrata sygnału (20 s bez odczytu, po zakończeniu szacowania)
        await pg.evaluate("()=>{dr=null;drOn=false;gpsAt=Date.now()-20000;gpsRaw=null;infoRefresh()}");await pg.wait_for_timeout(800)
        r=await pg.evaluate(CAR)
        t('utrata sygnału: napis o GPS i auto szare, lekko przezroczyste',r['cls'] and r['tx'].startswith('brak sygnału GPS') and abs(r['op']-0.8)<0.02 and 'grayscale(1)' in r['f'],r)
        await pg.screenshot(path=f'/tmp/shots/t580_brak_{VER.split()[-1]}.png')
        la,lo,hh=at(d);await fix(pg,la,lo,hh,12);await pg.wait_for_timeout(800)
        r=await pg.evaluate(CAR)
        t('odczyt GPS: auto znowu w zwykłym wyglądzie',not r['cls'] and r['op']>0.99 and 'grayscale' not in r['f'],r)
        # na postoju (ostatni odczyt bez ruchu) – bez zmian wyglądu
        await pg.evaluate("()=>{gpsOk.speed=0;gpsAt=Date.now()-30000;infoRefresh()}");await pg.wait_for_timeout(800)
        r=await pg.evaluate(CAR)
        t('postój bez odczytów – auto bez zmian',not r['cls'] and r['op']>0.99,r)
        # przed pierwszym odczytem po uruchomieniu – jak dotąd (klasa nofix, mocniej wyszarzone)
        r=await pg.evaluate("()=>{document.body.classList.add('nofix');const s=getComputedStyle($('carIcon'));return {f:s.filter}}")
        t('przed pierwszym odczytem (nofix) – jak dotąd: pełna szarość','grayscale(1)' in r['f'],r)
        await pg.evaluate("()=>document.body.classList.remove('nofix')")
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
