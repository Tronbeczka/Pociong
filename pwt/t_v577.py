# Wersja 577: napis u góry – „brak danych o ruchu” (serwer ruchu nie odpowiada) bez dopisku „· brak danych o korkach”; sam napis o korkach
# („brak danych o korkach”, „dane o korkach nieaktualne”) – gdy trasa liczona z danymi o ruchu, z własnym wyjaśnieniem po dotknięciu;
# tryb właściciela – oba napisy jak dotąd.
import asyncio,sys,os,math,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v577.html');VER=os.environ.get('VER','wersja 577')
INF="()=>{infoRefresh();const e=$('info');return e.style.display==='none'?'':e.textContent}"
EXPL="()=>{window.__dlg=null;dlg=function(a){window.__dlg=a;return Promise.resolve(false)};infoExplain();return new Promise(r=>setTimeout(()=>r(window.__dlg&&window.__dlg.text),200))}"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true','hint104':'1'})
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=400)
        await plan(pg,51.0300,16.7700)
        for _ in range(60):
            if await pg.evaluate("()=>!!(route&&route.steps&&route.steps.length>3)"):break
            await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{try{$('pick').style.display='none'}catch(e){}}")
        t('trasa i klucz ruchu (kontrola)',await pg.evaluate("()=>!!route&&!!ttKey"))
        # serwer ruchu nie odpowiada (trasa bez danych o ruchu) i próbkowanie korków się nie udaje
        tx=await pg.evaluate("()=>{ttSt='błąd: brak połączenia';route.fsErr=2;route.fsAt=0;return ("+INF+")()}")
        t('serwer ruchu nie odpowiada: „brak danych o ruchu” bez „· brak danych o korkach”','brak danych o ruchu' in tx and 'korkach' not in tx,tx)
        d=await pg.evaluate(EXPL)
        t('wyjaśnienie: dane o korkach niedostępne, trasa bez nich (jak dotąd)',bool(d) and 'Dane o korkach są chwilowo niedostępne – trasa jest liczona bez nich.' in d and 'przestały się odświeżać' not in d,(d or '')[:300])
        # trasa z danymi o ruchu, ale próbkowanie korków się nie udaje
        tx=await pg.evaluate("()=>{ttSt='OK';route.fsErr=2;route.fsAt=0;return ("+INF+")()}")
        t('trasa z danymi o ruchu, korki się nie pobierają: „brak danych o korkach”','brak danych o korkach' in tx and 'o ruchu' not in tx,tx)
        d=await pg.evaluate(EXPL)
        t('wyjaśnienie napisu o korkach (przestały się odświeżać, kolory i czas dojazdu)',bool(d) and 'Informacje o korkach na trasie przestały się odświeżać' in d and 'czas dojazdu' in d,(d or '')[:300])
        tx=await pg.evaluate("()=>{route.fsAt=Date.now()-300000;return ("+INF+")()}")
        d=await pg.evaluate(EXPL)
        t('„dane o korkach nieaktualne” – to samo wyjaśnienie','dane o korkach nieaktualne' in tx and bool(d) and 'Informacje o korkach na trasie przestały się odświeżać' in d,(tx,(d or '')[:200]))
        # wszystko działa – bez napisów o ruchu i korkach
        tx=await pg.evaluate("()=>{ttSt='OK';route.fsErr=0;return ("+INF+")()}")
        t('dane o ruchu i korkach działają – bez napisów o nich','ruchu' not in tx and 'korkach' not in tx,tx)
        # tryb właściciela – pełna diagnostyka (oba napisy)
        tx=await pg.evaluate("()=>{OWNER=true;ttSt='błąd: brak połączenia';flSt='błąd: test';route.fsErr=2;route.fsAt=0;const r=("+INF+")();OWNER=false;return r}")
        t('tryb właściciela: „ruch: …” i stan korków – jak dotąd','ruch: błąd: brak połączenia' in tx and 'błąd: test' in tx,tx)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
