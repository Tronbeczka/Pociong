# Wersja 583: utrata sygnału GPS – prędkościomierz przygaszony; w trybie HUD „brak sygnału GPS · …” nad czasem przyjazdu (bez trasy – sam napis)
# i przygaszona prędkość; po odczycie GPS – zwykły wygląd. Bez utraty sygnału – HUD i prędkościomierz jak dotąd.
# (584: przy symulowanej utracie sygnału także bez ostatniego odczytu z telefonu – gpsRaw=null; inaczej świeży odczyt sprzed chwili oznaczałby słaby sygnał)
import asyncio,sys,os,math,json,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v583.html');VER=os.environ.get('VER','wersja 583')
ST="()=>{infoRefresh();return new Promise(r=>setTimeout(()=>{const H=$('hud');r({cls:document.body.classList.contains('gpslost'),trip:$('hudTrip').textContent,nogps:H.classList.contains('nogps'),hs:+getComputedStyle($('hudSpd')).opacity,sp:+getComputedStyle($('speed')).opacity,bm:$('bmain').textContent})},400))}"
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
        await pg.evaluate("()=>$('hudBtn').onclick()");await pg.wait_for_timeout(600)
        r=await pg.evaluate(ST)
        t('HUD z sygnałem GPS: bez napisu o GPS, prędkość i prędkościomierz w pełni widoczne',not r['cls'] and 'GPS' not in r['trip'] and not r['nogps'] and r['hs']>0.99 and r['sp']>0.99 and r['trip'].startswith(r['bm']),r)
        await pg.evaluate("()=>{dr=null;drOn=false;gpsAt=Date.now()-20000;gpsRaw=null}");await pg.wait_for_timeout(300)
        r=await pg.evaluate(ST)
        t('utrata sygnału: w HUD „brak sygnału GPS · ” przed czasem przyjazdu, prędkość przygaszona',r['cls'] and r['nogps'] and r['trip'].startswith('brak sygnału GPS · '+r['bm']+' · ') and abs(r['hs']-0.4)<0.02,r)
        t('utrata sygnału: prędkościomierz na mapie przygaszony',abs(r['sp']-0.5)<0.02,r)
        await pg.screenshot(path=f'/tmp/shots/t583_hud_nogps_{VER.split()[-1]}.png')
        la,lo,hh=at(d);await fix(pg,la,lo,hh,12);await pg.wait_for_timeout(300)
        r=await pg.evaluate(ST)
        t('odczyt GPS: HUD i prędkościomierz jak dotąd',not r['cls'] and not r['nogps'] and 'GPS' not in r['trip'] and r['hs']>0.99 and r['sp']>0.99,r)
        await pg.evaluate("()=>$('hudX').click()");await pg.wait_for_timeout(300)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
