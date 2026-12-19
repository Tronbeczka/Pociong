# Wersja 284: „Co nowego” z wpisami 281–283; „ile do celu”: poprawna odmiana „1 minuty”
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v284.html');VER=os.environ.get('VER','wersja 284')
DLG="()=>$('dlg').classList.contains('open')?[...$('dlgP').querySelectorAll('.nw')].map(x=>x.textContent):null"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','seenVer':'280'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        q=None
        for _ in range(24):
            q=await pg.evaluate(DLG)
            if q:break
            await pg.wait_for_timeout(500)
        ix=[next((i for i,x in enumerate(q or []) if x.startswith(k)),-1) for k in ('Szukanie w ustawieniach','Słaba bateria','Lista „Przed nami”')]
        t('po aktualizacji z 280: trzy nowości (szukanie w ustawieniach, bateria, czytnik ekranu), od najnowszej',q and min(ix)>=0 and ix==sorted(ix),(ix,q))
        await pg.evaluate("()=>$('dlgOk').click()")
        await plan(pg,51.03,16.77)
        await pg.wait_for_function("()=>!!route&&!!endPt",timeout=40000)
        r=await pg.evaluate("""()=>{const o=routeRem,out=[];for(const s of [40,60,300,3600,3660,3700,7500]){routeRem=()=>s;out.push(etaText().replace(/ Przyjazd o \\d\\d:\\d\\d\\./,''))}routeRem=o;return out}""")
        exp=['około 1 minuty','około 1 minuty','około 5 minut','około 1 godziny.','około 1 godziny i 1 minuty','około 1 godziny i 2 minut','około 2 godzin i 5 minut']
        t('„ile do celu”: „około 1 minuty”, „… i 1 minuty”, „około 5 minut”, „2 godzin i 5 minut”',all(e in x for e,x in zip(exp,r)) and 'minut.' in r[2],r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
