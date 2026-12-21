# Wersja 322: szukanie w ustawieniach – „mikrofon” i „rozpoznawanie mowy” → „Polecenia głosowe – przykłady”, „mowa” → ustawienia głosu
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v322.html');VER=os.environ.get('VER','wersja 322')
RES="()=>getComputedStyle($('sFindRes')).display==='none'?null:[...$('sFindRes').querySelectorAll('button')].map(b=>b.querySelector('b').textContent+' | '+b.querySelector('small').textContent)"
async def q(pg,txt):
    await pg.fill('#sFind',txt);await pg.wait_for_timeout(250)
    return await pg.evaluate(RES)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>$('setfab').click()");await pg.wait_for_timeout(500)
        vis=await pg.evaluate("()=>getComputedStyle($('vhelp')).display!=='none'")
        for w in ('mikrofon','rozpoznawanie mowy'):
            L=await q(pg,w)
            t('„'+w+'”: „Polecenia głosowe – przykłady”',L and any(x.startswith('Polecenia głosowe – przykłady') for x in L) if vis else True,(L,vis))
        L=await q(pg,'mowa')
        t('„mowa”: ustawienia głosu (np. „Głos lektora”)',L and any(x.startswith('Głos lektora') for x in L),L)
        L=await q(pg,'bateria')
        t('„bateria” jak dotąd',L and L[0].startswith('Jazda i bateria |'),L)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
