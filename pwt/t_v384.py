# Wersja 384: „Wstecz” po komunikacie „Naciśnij Wstecz jeszcze raz…”, gdy w międzyczasie otwarto i zamknięto (Wstecz) okno – następne Wstecz
# znów pokazuje komunikat zamiast zamykać aplikację; podwójne Wstecz na mapie nadal zamyka aplikację
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v384.html');VER=os.environ.get('VER','wersja 384')
ST="""()=>({g:!!(history.state&&history.state.ppBack),srch:getComputedStyle($('srchBox')).display!=='none',
  toast:getComputedStyle($('evToast')).display!=='none'?$('evT1').textContent:''})"""
async def back(pg,ms=450):
    await pg.evaluate("()=>{history.back()}");await pg.wait_for_timeout(ms)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=500)
        await pg.click('#zin');await pg.wait_for_timeout(900)
        r=await pg.evaluate(ST);t('wpis w historii po dotknięciu',r['g'],r)
        await back(pg,300);r=await pg.evaluate(ST)
        t('Wstecz na mapie – komunikat „Naciśnij Wstecz jeszcze raz…”',r['toast'].startswith('Naciśnij Wstecz jeszcze raz'),r)
        await pg.click('#srchfab');await pg.wait_for_timeout(450)
        r=await pg.evaluate(ST);t('… w ciągu 3 s otwarta wyszukiwarka (wpis w historii)',r['srch'] and r['g'],r)
        await back(pg,300);r=await pg.evaluate(ST)
        t('Wstecz zamyka wyszukiwarkę, komunikat o zamykaniu znika',not r['srch'] and not r['toast'].startswith('Naciśnij'),r)
        await pg.wait_for_timeout(200);r=await pg.evaluate(ST)
        t('… wpis w historii z powrotem (dotąd brak – następne Wstecz zamykało aplikację)',r['g'],r)
        await back(pg,300);r=await pg.evaluate(ST)
        t('następne Wstecz – znów komunikat, aplikacja otwarta',pg.url.startswith(ORIGIN) and r['toast'].startswith('Naciśnij Wstecz jeszcze raz'),(pg.url,r))
        try:await pg.evaluate("()=>{history.back()}")
        except Exception:pass   # strona zamknięta w trakcie
        for _ in range(20):
            if not pg.url.startswith(ORIGIN):break
            await pg.wait_for_timeout(100)
        t('drugie Wstecz zaraz po komunikacie – zamyka aplikację',not pg.url.startswith(ORIGIN),pg.url)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
