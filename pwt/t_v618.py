# Wersja 618: „Co nowego” – wpisy 615–617 (po aktualizacji z 614)
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v618.html');VER=os.environ.get('VER','wersja 618')
DLG="()=>$('dlg').classList.contains('open')?[...$('dlgP').querySelectorAll('.nw')].map(x=>x.textContent):null"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','seenVer':'614'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        q=None
        for _ in range(24):
            q=await pg.evaluate(DLG)
            if q:break
            await pg.wait_for_timeout(500)
        nw=await pg.evaluate("()=>NEWS.filter(x=>x[0]>=615&&x[0]<=617).map(x=>x[0])")
        t('wpisy 615–617',sorted(nw)==[615,616,617],nw)
        exp=await pg.evaluate("()=>{const L=NEWS.filter(x=>x[0]>614).sort((a,b)=>b[0]-a[0]);return L.slice(0,7).map(x=>x[1]).concat(L.length>7?['…i więcej drobniejszych poprawek']:[])}")
        t('po aktualizacji z 614: lista „Co nowego” – wpisy 615–617',q is not None and q==exp,(q,exp))
        txt=await pg.evaluate("()=>NEWS.filter(x=>x[0]>=615&&x[0]<=617).map(x=>x[1]).join(' ')")
        import re
        t('wpisy bez form rodzajowych („…łeś”, „Pan”)',not re.search(r'łeś\b|łaś\b|\bPan\b',txt),txt)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
