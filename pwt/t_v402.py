# Wersja 402: dwa bezpośrednio po sobie „Wstecz” (drugie zaraz po obsłudze pierwszego) – kategoria ustawień → lista → zamknięte ustawienia,
# aplikacja zostaje otwarta; podwójne „Wstecz” na mapie nadal zamyka aplikację
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v402.html');VER=os.environ.get('VER','wersja 402')
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.click('#setfab');await pg.wait_for_timeout(600)
        await pg.evaluate("()=>{setCat('car')}");await pg.wait_for_timeout(500)
        # drugie „Wstecz” od razu po obsłudze pierwszego (własny słuchacz po słuchaczu aplikacji)
        await pg.evaluate("()=>{let n=0;addEventListener('popstate',function h(){if(++n===1){history.back()}else removeEventListener('popstate',h)})}")
        await pg.evaluate("()=>history.back()");await pg.wait_for_timeout(800)
        st=pg.url.startswith(ORIGIN) and await pg.evaluate("()=>({set:$('settings').classList.contains('open'),g:!!(history.state&&history.state.ppBack)})")
        t('dwa szybkie „Wstecz” w kategorii ustawień – ustawienia zamknięte, aplikacja otwarta, wpis w historii wraca',st and not st['set'] and st['g'],(pg.url,st))
        try:await pg.evaluate("()=>history.back()")
        except Exception:pass
        await pg.wait_for_timeout(300)
        ok=pg.url.startswith(ORIGIN) and await pg.evaluate("()=>getComputedStyle($('evToast')).display!=='none'&&/Wstecz jeszcze raz/.test($('evT1').textContent)")
        t('„Wstecz” na mapie – komunikat „Naciśnij Wstecz jeszcze raz…”',ok)
        try:await pg.evaluate("()=>history.back()")
        except Exception:pass
        for _ in range(20):
            if not pg.url.startswith(ORIGIN):break
            await pg.wait_for_timeout(100)
        t('drugie „Wstecz” po komunikacie – zamyka aplikację',not pg.url.startswith(ORIGIN),pg.url)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
