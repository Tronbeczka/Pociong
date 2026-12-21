# Wersja 304: „Co nowego” – wpisy 301–303 (od 300: trzy nowe, od najnowszej)
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v304.html');VER=os.environ.get('VER','wersja 304')
DLG="()=>$('dlg').classList.contains('open')?[...$('dlgP').querySelectorAll('.nw')].map(x=>x.textContent):null"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','seenVer':'300'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        q=None
        for _ in range(24):
            q=await pg.evaluate(DLG)
            if q:break
            await pg.wait_for_timeout(500)
        nw=await pg.evaluate("()=>NEWS.filter(x=>x[0]>=301&&x[0]<=303).map(x=>x[0]+' '+x[1])")
        t('wpisy 301–303: przystanki, ograniczenie, stacja paliw po drodze',[x[:3] for x in nw]==['303','302','301'] and nw[0].startswith('303 Przystanki głosem') and nw[1].startswith('302 Zapytaj „jakie ograniczenie?”') and nw[2].startswith('301 Powiedz „stacja paliw po drodze”'),nw)
        exp=await pg.evaluate("()=>{const L=NEWS.filter(x=>x[0]>300).sort((a,b)=>b[0]-a[0]);return L.slice(0,7).map(x=>x[1]).concat(L.length>7?['…i więcej drobniejszych poprawek']:[])}")
        t('po aktualizacji z 300: nowości od najnowszej',q==exp and len(q)>=3,(q,exp))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
