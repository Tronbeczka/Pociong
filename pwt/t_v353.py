# Wersja 353: „zamknij” / „wstecz” / „schowaj listę” głosem zamyka otwarte okno (jak „Wstecz”); „tryb HUD” / „wyłącz HUD”; „zakończ HUD” nie kończy trasy;
# „Wstecz” w czasie alarmu „Nadjeżdża pociąg” nic nie robi (bez podpowiedzi pod alarmem, aplikacja zostaje); pomoc głosowa z nowymi przykładami
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v353.html');VER=os.environ.get('VER','wersja 353')
async def ask(pg,txt,ms=6000):
    await pg.evaluate("()=>{window.__sp=[]}")
    await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt)
    for _ in range(ms//250):
        if await pg.evaluate("()=>window.__sp.length>=1"):break
        await pg.wait_for_timeout(250)
    await pg.wait_for_timeout(250)
    return await pg.evaluate("()=>window.__sp.slice()")
SH="()=>{const sh=id=>getComputedStyle($(id)).display!=='none';return {hud:sh('hud'),sl:sh('stepList'),rep:sh('repSheet'),xb:sh('xBoard'),srch:sh('srchBox'),al:sh('alarm'),route:!!route&&!!nav,g:!!(history.state&&history.state.ppBack),toast:sh('evToast')?$('evT1').textContent:''}}"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{const o=speak;speak=function(x){(window.__sp=window.__sp||[]).push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        await plan(pg,51.03,16.77)
        await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000)
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        await fix(pg,51.1079,17.0385,30,10);await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{stepListOpen()}");await pg.wait_for_timeout(300)
        sp=await ask(pg,'zamknij listę');r=await pg.evaluate(SH)
        t('„zamknij listę” – lista „Przed nami” zamknięta, odpowiedź „Zamknięte”, trasa zostaje',not r['sl'] and r['route'] and sp==['Zamknięte'],(sp,r))
        await pg.evaluate("()=>{$('repfab').click()}");await pg.wait_for_timeout(300)
        sp=await ask(pg,'zamknij');r=await pg.evaluate(SH)
        t('„zamknij” – panel zgłoszeń zamknięty',not r['rep'] and sp==['Zamknięte'],(sp,r))
        await pg.evaluate("()=>{showWhere()}");await pg.wait_for_timeout(300)
        sp=await ask(pg,'wstecz');r=await pg.evaluate(SH)
        t('„wstecz” – karta „Gdzie jestem” zamknięta',not r['xb'] and sp==['Zamknięte'],(sp,r))
        sp=await ask(pg,'zamknij');r=await pg.evaluate(SH)
        t('„zamknij” bez otwartego okna – „Nie ma otwartego okna”, trasa zostaje',sp==['Nie ma otwartego okna'] and r['route'],(sp,r))
        sp=await ask(pg,'tryb HUD');r=await pg.evaluate(SH)
        t('„tryb HUD” – włącza tryb HUD z podpowiedzią',r['hud'] and sp==['Tryb HUD. Połóż telefon pod przednią szybą.'],(sp,r))
        sp=await ask(pg,'zakończ HUD');r=await pg.evaluate(SH)
        t('„zakończ HUD” – wyłącza HUD, trasa zostaje (dotąd kończyło trasę)',not r['hud'] and r['route'] and sp==['Wyłączono tryb HUD'],(sp,r))
        sp=await ask(pg,'wyłącz HUD')
        t('„wyłącz HUD”, gdy wyłączony – „Tryb HUD jest wyłączony”',sp==['Tryb HUD jest wyłączony'],sp)
        # alarm: „Wstecz” nic nie robi
        await pg.click('#setfab');await pg.wait_for_timeout(300);await pg.evaluate("()=>{closeSettings()}");await pg.wait_for_timeout(500)   # dotknięcie – aktywacja strony
        await pg.evaluate("()=>{alarm.dis=null;window.__alT=setInterval(()=>showAlarm(30,400,'t1'),400);showAlarm(30,400,'t1')}");await pg.wait_for_timeout(700)
        r0=await pg.evaluate(SH)
        await pg.evaluate("()=>{history.back()}");await pg.wait_for_timeout(600)
        r=await pg.evaluate(SH)
        t('alarm „Nadjeżdża pociąg”: „Wstecz” nic nie robi – alarm zostaje, bez podpowiedzi o zamykaniu, wpis w historii z powrotem',r0['al'] and r['al'] and not r['toast'].startswith('Naciśnij') and r['g'],(r0,r))
        await pg.evaluate("()=>{history.back()}");await pg.wait_for_timeout(600)
        t('… także drugie „Wstecz” – aplikacja działa dalej',await pg.evaluate("()=>typeof gpsOk!=='undefined'&&getComputedStyle($('alarm')).display!=='none'"))
        await pg.evaluate("()=>{clearInterval(window.__alT);$('alOk').click()}");await pg.wait_for_timeout(300)
        h=await pg.evaluate("()=>VHELP.flat()")
        t('pomoc głosowa: przykłady „Tryb HUD” i „Zamknij”','Tryb HUD' in h and 'Zamknij' in h,h[-8:])
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
