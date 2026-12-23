# Wersja 459: „Co nowego” – wpisy 453, 454, 455, 457, 458 (po aktualizacji z 452; 456 opisany razem z 457)
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v459.html');VER=os.environ.get('VER','wersja 459')
DLG="()=>$('dlg').classList.contains('open')?[...$('dlgP').querySelectorAll('.nw')].map(x=>x.textContent):null"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','seenVer':'452'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        q=None
        for _ in range(24):
            q=await pg.evaluate(DLG)
            if q:break
            await pg.wait_for_timeout(500)
        nw=await pg.evaluate("()=>NEWS.filter(x=>x[0]>=453&&x[0]<=458).map(x=>x[0])")
        t('wpisy 453, 454, 455, 457, 458',sorted(nw)==[453,454,455,457,458],nw)
        exp=await pg.evaluate("()=>{const L=NEWS.filter(x=>x[0]>452).sort((a,b)=>b[0]-a[0]);return L.slice(0,7).map(x=>x[1]).concat(L.length>7?['…i więcej drobniejszych poprawek']:[])}")
        t('po aktualizacji z 452: lista „Co nowego” – wpisy 458, 457, 455, 454, 453',q is not None and q==exp,(q,exp))
        txt=await pg.evaluate("()=>NEWS.filter(x=>x[0]>=453&&x[0]<=458).map(x=>x[1]).join(' ')")
        import re
        t('wpisy bez form rodzajowych („…łeś”, „Pan”)',not re.search(r'łeś\b|łaś\b|\bPan\b',txt),txt)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
