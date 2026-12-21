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
        # (wersja 300) lista rośnie z każdą wersją – wpisy 281–283 sprawdzamy w tablicy NEWS, a okienko porównujemy z oczekiwaną listą z tej tablicy
        nw=await pg.evaluate("()=>NEWS.filter(x=>x[0]>=281&&x[0]<=283).map(x=>x[0]+' '+x[1])")
        t('wpisy 281–283: szukanie w ustawieniach, bateria, czytnik ekranu',[x[:3] for x in nw]==['283','282','281'] and nw[0].startswith('283 Szukanie w ustawieniach') and nw[1].startswith('282 Słaba bateria') and nw[2].startswith('281 Lista „Przed nami”'),nw)
        exp=await pg.evaluate("()=>{const L=NEWS.filter(x=>x[0]>280).sort((a,b)=>b[0]-a[0]);return L.slice(0,7).map(x=>x[1]).concat(L.length>7?['…i więcej drobniejszych poprawek']:[])}")
        t('po aktualizacji z 280: nowości od najnowszej (najwyżej 7 i „…więcej”)',q==exp,(q,exp))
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
