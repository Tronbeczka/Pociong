# Wersja 364: „Co nowego” – wpisy 362 i 363 (po aktualizacji z 361); przykłady „Kraków” i „Znajdź nocleg” w pomocy głosowej
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v364.html');VER=os.environ.get('VER','wersja 364')
DLG="()=>$('dlg').classList.contains('open')?[...$('dlgP').querySelectorAll('.nw')].map(x=>x.textContent):null"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','seenVer':'361'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        q=None
        for _ in range(24):
            q=await pg.evaluate(DLG)
            if q:break
            await pg.wait_for_timeout(500)
        nw=await pg.evaluate("()=>NEWS.filter(x=>x[0]===362||x[0]===363).sort((a,b)=>b[0]-a[0]).map(x=>x[1])")
        t('wpisy 362 (nazwa miejsca) i 363 („znajdź …”)',len(nw)==2 and '„znajdź nocleg”' in nw[0] and '„Kraków”' in nw[1],nw)
        exp=await pg.evaluate("()=>{const L=NEWS.filter(x=>x[0]>361).sort((a,b)=>b[0]-a[0]);return L.slice(0,7).map(x=>x[1]).concat(L.length>7?['…i więcej drobniejszych poprawek']:[])}")
        t('po aktualizacji z 361: lista „Co nowego” – najnowsze wpisy od 362 (najwyżej 7)',q is not None and q==exp,(q,exp))
        h=await pg.evaluate("()=>VHELP.flat()")
        t('pomoc głosowa: przykłady „Kraków” i „Znajdź nocleg”','Kraków' in h and 'Znajdź nocleg' in h,h[:6])
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
