# Wersja 374: „Co nowego” – wpisy 372 i 373 (po aktualizacji z 371)
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v374.html');VER=os.environ.get('VER','wersja 374')
DLG="()=>$('dlg').classList.contains('open')?[...$('dlgP').querySelectorAll('.nw')].map(x=>x.textContent):null"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','seenVer':'371'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        q=None
        for _ in range(24):
            q=await pg.evaluate(DLG)
            if q:break
            await pg.wait_for_timeout(500)
        nw=await pg.evaluate("()=>NEWS.filter(x=>x[0]===372||x[0]===373).sort((a,b)=>b[0]-a[0]).map(x=>x[1])")
        t('wpisy 372 („Wstecz” do widoku jazdy) i 373 (ustawienia i zgłoszenia w poziomie)',len(nw)==2 and 'w poziomie' in nw[0] and '„Wstecz”' in nw[1],nw)
        exp=await pg.evaluate("()=>{const L=NEWS.filter(x=>x[0]>371).sort((a,b)=>b[0]-a[0]);return L.slice(0,7).map(x=>x[1]).concat(L.length>7?['…i więcej drobniejszych poprawek']:[])}")
        t('po aktualizacji z 371: lista „Co nowego” – najnowsze wpisy od 372 (najwyżej 7)',q is not None and q==exp,(q,exp))

        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
