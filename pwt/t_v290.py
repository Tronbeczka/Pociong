# Wersja 290: „Przed nami” – godzina przyjazdu przy celu (jak na pasku dolnym); szukanie w ustawieniach – „Osiągnięcia i nowe samochody”
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v290.html');VER=os.environ.get('VER','wersja 290')
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        # szukanie: osiągnięcia
        await pg.evaluate("()=>$('setfab').click()");await pg.wait_for_timeout(400)
        await pg.fill('#sFind','nagrody');await pg.wait_for_timeout(250)
        L=await pg.evaluate("()=>[...$('sFindRes').querySelectorAll('button')].map(b=>b.querySelector('b').textContent+' | '+b.querySelector('small').textContent)")
        t('„nagrody” → „Osiągnięcia i nowe samochody”',L and L[0].startswith('Osiągnięcia i nowe samochody | '),L)
        await pg.click('#sFindRes button:has-text("Osiągnięcia i nowe samochody")');await pg.wait_for_timeout(400)
        t('wynik otwiera ekran osiągnięć',await pg.evaluate("()=>$('achv').classList.contains('open')"))
        await pg.evaluate("()=>{$('achv').classList.remove('open');closeSettings()}")
        # trasa – lista „Przed nami”
        await plan(pg,51.03,16.77)
        await pg.wait_for_function("()=>!!route&&!!nav",timeout=40000)
        await pg.evaluate("()=>{$('pick').style.display='none'}")
        await fix(pg,51.1079,17.0385,30,10);await pg.wait_for_timeout(600);await fix(pg,51.1079,17.0385,30,10);await pg.wait_for_timeout(900)
        await pg.evaluate("()=>$('banner').click()");await pg.wait_for_timeout(400)
        r=await pg.evaluate("""()=>{const rows=[...document.querySelectorAll('#stepList .slL>div')].filter(x=>x.style.display!=='none'),last=rows[rows.length-1];
          return {b:last.querySelector('b').textContent,s:[...last.querySelectorAll('small')].map(x=>x.textContent)}}""")
        bar=await pg.evaluate("()=>{const m=/przyjazd (\\d\\d:\\d\\d)/.exec(document.getElementById('bar').textContent);return m?m[1]:null}")
        # (od wersji 364: lista i pasek liczą godzinę w różnych chwilach – na przełomie minuty mogą się różnić o 1 min; regresja 364 trafiła 06:41/06:42)
        def mins(x):h,m=x.split(':');return int(h)*60+int(m)
        ok=r['b'].startswith('Cel podróży') and bar and len(r['s'])==1 and r['s'][0].startswith('przyjazd ok. ') and abs((mins(r['s'][0][-5:])-mins(bar)+720)%1440-720)<=1
        t('ostatnia pozycja – cel z „przyjazd ok. GG:MM” (ta sama godzina co na pasku dolnym, ±1 min na przełomie minuty)',ok,(r,bar))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
