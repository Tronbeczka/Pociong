# Wersja 367: „Co nowego” – wpisy 365 i 366 (po aktualizacji z 364); przykład „Widok 2D” w pomocy głosowej
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v367.html');VER=os.environ.get('VER','wersja 367')
DLG="()=>$('dlg').classList.contains('open')?[...$('dlgP').querySelectorAll('.nw')].map(x=>x.textContent):null"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','seenVer':'364'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        q=None
        for _ in range(24):
            q=await pg.evaluate(DLG)
            if q:break
            await pg.wait_for_timeout(500)
        nw=await pg.evaluate("()=>NEWS.filter(x=>x[0]===365||x[0]===366).sort((a,b)=>b[0]-a[0]).map(x=>x[1])")
        t('wpisy 365 (widok 2D/3D) i 366 (podgląd manewru)',len(nw)==2 and '„Przed nami”' in nw[0] and '„widok 2D”' in nw[1],nw)
        exp=await pg.evaluate("()=>{const L=NEWS.filter(x=>x[0]>364).sort((a,b)=>b[0]-a[0]);return L.slice(0,7).map(x=>x[1]).concat(L.length>7?['…i więcej drobniejszych poprawek']:[])}")
        t('po aktualizacji z 364: lista „Co nowego” – najnowsze wpisy od 365 (najwyżej 7)',q is not None and q==exp,(q,exp))
        t('pomoc głosowa: przykład „Widok 2D”',await pg.evaluate("()=>VHELP.flat().includes('Widok 2D')"))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
