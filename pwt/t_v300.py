# Wersja 300: „Co nowego” – wpisy 294–299 (od 293: trzy nowe, od najnowszej)
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v300.html');VER=os.environ.get('VER','wersja 300')
DLG="()=>$('dlg').classList.contains('open')?[...$('dlgP').querySelectorAll('.nw')].map(x=>x.textContent):null"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','seenVer':'293'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        q=None
        for _ in range(24):
            q=await pg.evaluate(DLG)
            if q:break
            await pg.wait_for_timeout(500)
        nw=await pg.evaluate("()=>NEWS.filter(x=>x[0]>=294&&x[0]<=299).map(x=>x[0]+' '+x[1])")
        t('wpisy 294–299: „Gdzie jestem” przy przejeździe, „pomoc”, fotoradar z ograniczeniem',[x[:3] for x in nw]==['299','295','294'] and nw[0].startswith('299 „Gdzie jestem” przy przejeździe') and nw[1].startswith('295 Polecenia głosowe') and nw[2].startswith('294 Przy fotoradarze'),nw)
        exp=await pg.evaluate("()=>{const L=NEWS.filter(x=>x[0]>293).sort((a,b)=>b[0]-a[0]);return L.slice(0,7).map(x=>x[1]).concat(L.length>7?['…i więcej drobniejszych poprawek']:[])}")
        t('po aktualizacji z 293: nowości od najnowszej',q==exp and len(q)>=3,(q,exp))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
