# Wersja 383: „Co nowego” – wpisy 379–382 (po aktualizacji z 378); przykłady w pomocy głosowej
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v383.html');VER=os.environ.get('VER','wersja 383')
DLG="()=>$('dlg').classList.contains('open')?[...$('dlgP').querySelectorAll('.nw')].map(x=>x.textContent):null"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','seenVer':'378'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        q=None
        for _ in range(24):
            q=await pg.evaluate(DLG)
            if q:break
            await pg.wait_for_timeout(500)
        nw=await pg.evaluate("()=>NEWS.filter(x=>x[0]>=379&&x[0]<=382).map(x=>x[0])")
        t('wpisy 379–382',sorted(nw)==[379,380,381,382],nw)
        vh=await pg.evaluate("()=>['Zróbmy przerwę','Ile paliwa zostało?','Przystanek na stacji'].map(x=>VHELP.flat().includes(x))")
        t('pomoc głosowa: „Zróbmy przerwę” (od wersji 605; dotąd „Jestem zmęczony”), „Ile paliwa zostało?”, „Przystanek na stacji”',vh==[True,True,True],vh)
        exp=await pg.evaluate("()=>{const L=NEWS.filter(x=>x[0]>378).sort((a,b)=>b[0]-a[0]);return L.slice(0,7).map(x=>x[1]).concat(L.length>7?['…i więcej drobniejszych poprawek']:[])}")
        t('po aktualizacji z 378: lista „Co nowego” – najnowsze wpisy od 379',q is not None and q==exp,(q,exp))
        # przykłady z pomocy działają (nie „Nie rozumiem”)
        await pg.evaluate("()=>{try{$('dlgOk').click()}catch(e){}}")
        for ph in ['Zróbmy przerwę','Ile paliwa zostało?','Przystanek na stacji']:
            await pg.evaluate("()=>{window.__sp=[];const o=window.__spo||speak;window.__spo=o;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
            await pg.evaluate("(x)=>window.voiceCmd(x)",ph);await pg.wait_for_timeout(600)
            sp=await pg.evaluate("()=>window.__sp.slice()")
            t(f'„{ph}” – rozpoznane',sp and not any(x.startswith('Nie rozumiem') for x in sp),sp)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
