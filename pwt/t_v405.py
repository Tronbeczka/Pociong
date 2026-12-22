# Wersja 405: „Co nowego” – wpisy 400, 401, 403, 404 (po aktualizacji z 399); przykłady „Jedziemy”, „Czy będzie padać?”
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v405.html');VER=os.environ.get('VER','wersja 405')
DLG="()=>$('dlg').classList.contains('open')?[...$('dlgP').querySelectorAll('.nw')].map(x=>x.textContent):null"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','seenVer':'399'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        q=None
        for _ in range(24):
            q=await pg.evaluate(DLG)
            if q:break
            await pg.wait_for_timeout(500)
        nw=await pg.evaluate("()=>NEWS.filter(x=>x[0]>=400&&x[0]<=404).map(x=>x[0])")
        t('wpisy 400, 401, 403, 404',sorted(nw)==[400,401,403,404],nw);t('pomoc głosowa: „Jedziemy”, „Czy będzie padać?”',await pg.evaluate("()=>VHELP.flat().includes('Jedziemy')&&VHELP.flat().includes('Czy będzie padać?')"))
        exp=await pg.evaluate("()=>{const L=NEWS.filter(x=>x[0]>399).sort((a,b)=>b[0]-a[0]);return L.slice(0,7).map(x=>x[1]).concat(L.length>7?['…i więcej drobniejszych poprawek']:[])}")
        t('po aktualizacji z 399: lista „Co nowego” – wpisy 404, 403, 401, 400',q is not None and q==exp,(q,exp))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
