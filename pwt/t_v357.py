# Wersja 357: „Co nowego” – wpisy dla wersji 353, 354 i 356 (po aktualizacji z 351)
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v357.html');VER=os.environ.get('VER','wersja 357')
DLG="()=>$('dlg').classList.contains('open')?[...$('dlgP').querySelectorAll('.nw')].map(x=>x.textContent):null"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','seenVer':'351'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        q=None
        for _ in range(24):
            q=await pg.evaluate(DLG)
            if q:break
            await pg.wait_for_timeout(500)
        nw=await pg.evaluate("()=>NEWS.filter(x=>x[0]>=353&&x[0]<=357).sort((a,b)=>b[0]-a[0]).map(x=>x[1])")
        t('wpisy 353 („zamknij”, „tryb HUD”), 354 (znaki przestankowe) i 356 (odpowiedzi na pytania w okienkach)',len(nw)==3 and '„zamknij”' in nw[2] and '„tryb HUD”' in nw[2] and 'znak zapytania' in nw[1] and 'okienku' in nw[0],nw)
        exp=await pg.evaluate("()=>{const L=NEWS.filter(x=>x[0]>351).sort((a,b)=>b[0]-a[0]);return L.slice(0,7).map(x=>x[1]).concat(L.length>7?['…i więcej drobniejszych poprawek']:[])}")
        t('po aktualizacji z 351: nowości od najnowszej, w tym trzy z 353–356 (test odporny na nowsze wpisy)',q is not None and q==exp and all(x in q for x in nw),(q,exp))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
