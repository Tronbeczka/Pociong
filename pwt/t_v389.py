# Wersja 389: „Co nowego” – wpisy 385–388 (po aktualizacji z 384); przykłady w pomocy głosowej
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v389.html');VER=os.environ.get('VER','wersja 389')
DLG="()=>$('dlg').classList.contains('open')?[...$('dlgP').querySelectorAll('.nw')].map(x=>x.textContent):null"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','seenVer':'384'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        q=None
        for _ in range(24):
            q=await pg.evaluate(DLG)
            if q:break
            await pg.wait_for_timeout(500)
        nw=await pg.evaluate("()=>NEWS.filter(x=>x[0]>=385&&x[0]<=388).map(x=>x[0])")
        t('wpisy 385–388',sorted(nw)==[385,386,387,388],nw)
        vh=await pg.evaluate("()=>['Jedź do ostatniego celu','Pokaż ulubione','Dodaj do ulubionych'].map(x=>VHELP.flat().includes(x))")
        t('pomoc głosowa: „Jedź do ostatniego celu”, „Pokaż ulubione”, „Dodaj do ulubionych”',vh==[True,True,True],vh)
        exp=await pg.evaluate("()=>{const L=NEWS.filter(x=>x[0]>384).sort((a,b)=>b[0]-a[0]);return L.slice(0,7).map(x=>x[1]).concat(L.length>7?['…i więcej drobniejszych poprawek']:[])}")
        t('po aktualizacji z 384: lista „Co nowego” – najnowsze wpisy od 385',q is not None and q==exp,(q,exp))
        # przykłady z pomocy działają (nie „Nie rozumiem”)
        await pg.evaluate("()=>{try{$('dlgOk').click()}catch(e){}}")
        for ph in ['Jedź do ostatniego celu','Pokaż ulubione','Dodaj do ulubionych']:
            await pg.evaluate("()=>{window.__sp=[];const o=window.__spo||speak;window.__spo=o;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
            await pg.evaluate("(x)=>window.voiceCmd(x)",ph);await pg.wait_for_timeout(600)
            sp=await pg.evaluate("()=>window.__sp.slice()")
            t(f'„{ph}” – rozpoznane',sp and not any(x.startswith('Nie rozumiem') for x in sp),sp)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
