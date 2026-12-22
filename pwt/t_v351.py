# Wersja 351: „Co nowego” – wpisy dla wersji 348–350 (po aktualizacji z 347)
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v351.html');VER=os.environ.get('VER','wersja 351')
DLG="()=>$('dlg').classList.contains('open')?[...$('dlgP').querySelectorAll('.nw')].map(x=>x.textContent):null"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','seenVer':'347'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        q=None
        for _ in range(24):
            q=await pg.evaluate(DLG)
            if q:break
            await pg.wait_for_timeout(500)
        nw=await pg.evaluate("()=>NEWS.filter(x=>x[0]>=348&&x[0]<=351).sort((a,b)=>b[0]-a[0]).map(x=>x[0]+': '+x[1])")
        t('wpisy 348–350: „Wstecz”, HUD, telefon w poziomie',len(nw)==3 and '„Wstecz”' in nw[2] and 'HUD' in nw[1] and 'w poziomie' in nw[0],nw)
        # (od wersji 357 test nie zakłada, że nowszych wpisów nie ma – lista to najnowsze od 348 w górę, najwyżej 7)
        exp=await pg.evaluate("()=>{const L=NEWS.filter(x=>x[0]>347).sort((a,b)=>b[0]-a[0]);return L.slice(0,7).map(x=>x[1]).concat(L.length>7?['…i więcej drobniejszych poprawek']:[])}")
        own=await pg.evaluate("()=>NEWS.filter(x=>x[0]>=348&&x[0]<=350).sort((a,b)=>b[0]-a[0]).map(x=>x[1])")
        t('po aktualizacji z 347: lista „Co nowego” od najnowszej, z trzema nowościami 348–350',q is not None and q==exp and all(x in q for x in own) and q.index(own[0])<q.index(own[2]),(q,exp))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
