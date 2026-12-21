# Wersja 313: „Co nowego” – wpis dla wersji 310 (od 306: jedna nowość)
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v313.html');VER=os.environ.get('VER','wersja 313')
DLG="()=>$('dlg').classList.contains('open')?[...$('dlgP').querySelectorAll('.nw')].map(x=>x.textContent):null"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','seenVer':'306'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        q=None
        for _ in range(24):
            q=await pg.evaluate(DLG)
            if q:break
            await pg.wait_for_timeout(500)
        nw=await pg.evaluate("()=>NEWS.filter(x=>x[0]===310).map(x=>x[1])")
        t('wpis 310: nowe polecenia głosowe',nw==['Więcej poleceń głosowych: „gdzie zaparkować”, „jedź do najbliższej stacji paliw”, „pokaż całą trasę”, „o której dojadę”, „gdzie jest moje auto”'],nw)
        exp=await pg.evaluate("()=>{const L=NEWS.filter(x=>x[0]>306).sort((a,b)=>b[0]-a[0]);return L.slice(0,7).map(x=>x[1]).concat(L.length>7?['…i więcej drobniejszych poprawek']:[])}")
        t('po aktualizacji z 306: nowości od najnowszej',q==exp and len(q)>=1,(q,exp))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
