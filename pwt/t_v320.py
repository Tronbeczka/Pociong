# Wersja 320: „Co nowego” – wpisy dla wersji 315, 317, 319 (od 313); przykłady poleceń z „Jak dojechać do Sky Tower?” i „Anuluj”
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v320.html');VER=os.environ.get('VER','wersja 320')
DLG="()=>$('dlg').classList.contains('open')?[...$('dlgP').querySelectorAll('.nw')].map(x=>x.textContent):null"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','seenVer':'313'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        q=None
        for _ in range(24):
            q=await pg.evaluate(DLG)
            if q:break
            await pg.wait_for_timeout(500)
        nw=await pg.evaluate("()=>NEWS.filter(x=>x[0]>313&&x[0]<=320).map(x=>x[0])")   # (wersja 326) późniejsze wpisy nie zmieniają wyniku
        t('wpisy 319, 317, 315',nw==[319,317,315],nw)
        exp=await pg.evaluate("()=>{const L=NEWS.filter(x=>x[0]>313).sort((a,b)=>b[0]-a[0]);return L.slice(0,7).map(x=>x[1]).concat(L.length>7?['…i więcej drobniejszych poprawek']:[])}")
        t('po aktualizacji z 313: nowości od najnowszej',q==exp and len(q)>=3,(q,exp))
        await pg.evaluate("()=>{if($('dlg').classList.contains('open'))$('dlgOk').click()}");await pg.wait_for_timeout(400)
        await pg.evaluate("()=>{voiceHelp()}");await pg.wait_for_timeout(300)
        L=await pg.evaluate("()=>[...$('dlgP').querySelectorAll('.nw')].map(x=>x.textContent).join(' ')")
        t('przykłady: „Jak dojechać do Sky Tower?” i „Anuluj”',('„Jak dojechać do Sky Tower?”' in L) and ('„Anuluj”' in L),L)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
