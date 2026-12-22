# Wersja 376: „Co nowego” – wpis 375 (po aktualizacji z 374); przykład „Test ostrzeżenia” w pomocy głosowej
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v376.html');VER=os.environ.get('VER','wersja 376')
DLG="()=>$('dlg').classList.contains('open')?[...$('dlgP').querySelectorAll('.nw')].map(x=>x.textContent):null"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','seenVer':'374'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        q=None
        for _ in range(24):
            q=await pg.evaluate(DLG)
            if q:break
            await pg.wait_for_timeout(500)
        nw=await pg.evaluate("()=>NEWS.filter(x=>x[0]===375).map(x=>x[1])")
        t('wpis 375: przykładowe ostrzeżenie',len(nw)==1 and '„test ostrzeżenia”' in nw[0],nw)
        t('pomoc głosowa: przykład „Test ostrzeżenia”',await pg.evaluate("()=>VHELP.flat().includes('Test ostrzeżenia')"))
        exp=await pg.evaluate("()=>{const L=NEWS.filter(x=>x[0]>374).sort((a,b)=>b[0]-a[0]);return L.slice(0,7).map(x=>x[1]).concat(L.length>7?['…i więcej drobniejszych poprawek']:[])}")
        t('po aktualizacji z 374: lista „Co nowego” – najnowsze wpisy od 375 (najwyżej 7)',q is not None and q==exp,(q,exp))

        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
