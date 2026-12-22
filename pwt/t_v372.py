# Wersja 372: „Wstecz” w podglądzie manewru i w widoku całej trasy – powrót do widoku jazdy (bez podpowiedzi o zamykaniu aplikacji)
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v372.html');VER=os.environ.get('VER','wersja 372')
ST="()=>({ovw:!!ovw,free:freeCam,tilt:tiltDeg,toast:getComputedStyle($('evToast')).display!=='none'?$('evT1').textContent:'',g:!!(history.state&&history.state.ppBack)})"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        await plan(pg,51.03,16.77)
        await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000)
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        for i in range(3):
            await fix(pg,51.1079+i*0.0002,17.0385+i*0.0001,30,12);await pg.wait_for_timeout(300)
        await pg.click('#setfab');await pg.wait_for_timeout(300);await pg.evaluate("()=>{closeSettings()}");await pg.wait_for_timeout(500)   # dotknięcie – aktywacja strony
        # podgląd manewru
        await pg.evaluate("()=>{stepListOpen()}");await pg.wait_for_timeout(300)
        await pg.evaluate("()=>{[...$('stepList').querySelectorAll('.slL>div.pv')][2].click()}");await pg.wait_for_timeout(2600)
        r0=await pg.evaluate(ST)
        await pg.evaluate("()=>{$('evToast').style.display='none';history.back()}");await pg.wait_for_timeout(2800)
        r=await pg.evaluate(ST)
        t('podgląd manewru + „Wstecz” – z powrotem widok jazdy (3D), bez podpowiedzi o zamykaniu',r0['ovw'] and r0['free'] and not r['ovw'] and not r['free'] and r['tilt']==50 and not r['toast'].startswith('Naciśnij'),(r0,r))
        await pg.wait_for_timeout(400);r=await pg.evaluate(ST)
        t('… wpis w historii z powrotem (następne „Wstecz” też zadziała)',r['g'],r)
        # widok całej trasy
        await pg.evaluate("()=>{routeOverview()}");await pg.wait_for_timeout(2600)
        r0=await pg.evaluate(ST)
        await pg.evaluate("()=>{history.back()}");await pg.wait_for_timeout(2800)
        r=await pg.evaluate(ST)
        t('widok całej trasy + „Wstecz” – z powrotem widok jazdy',r0['ovw'] and not r['ovw'] and not r['free'] and not r['toast'].startswith('Naciśnij'),(r0,r))
        # widok jazdy + „Wstecz” – jak dotąd podpowiedź
        await pg.wait_for_timeout(400);await pg.evaluate("()=>{history.back()}");await pg.wait_for_timeout(500)
        r=await pg.evaluate(ST)
        t('w widoku jazdy „Wstecz” – jak dotąd „Naciśnij Wstecz jeszcze raz…”',r['toast'].startswith('Naciśnij Wstecz jeszcze raz'),r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
