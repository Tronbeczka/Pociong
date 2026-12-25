# Wersja 561: przy ręcznym pobieraniu (mapa okolicy, trasa offline w ustawieniach i w planerze) – prośba o pamięć trwałą, gdy jej nie ma;
# gdy już jest – bez prośby; bez pobierania (sam start, zwykła jazda) – bez prośby; brak API – bez błędów
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v561.html');VER=os.environ.get('VER','wersja 561')
STUB="(have)=>{window.__ps=0;const S=navigator.storage;S.persisted=()=>Promise.resolve(have);S.persist=()=>{window.__ps++;return Promise.resolve(true)};window.__ft=0;routeOffline=async()=>{window.__ft++;return {tiles:0}};tileBuf=async()=>{window.__ft++}}"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,app=APP,ls={'wxMap':'false','xhint':'true'})
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=600)
        t('wersja',await pg.evaluate("()=>$('ver').textContent")==VER)
        await pg.evaluate(STUB,False);await pg.wait_for_timeout(1500)
        t('bez pobierania (start, mapa) – bez prośby o pamięć trwałą',await pg.evaluate("()=>window.__ps")==0)
        await pg.evaluate("()=>$('dlarea').click()");await pg.wait_for_timeout(800)
        t('„Pobierz mapę okolicy”: prośba o pamięć trwałą (raz)',await pg.evaluate("()=>window.__ps")==1,await pg.evaluate("()=>window.__ps"))
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate("(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}",['Kąty Wrocławskie',51.03,16.77])
        for _ in range(60):
            if await pg.evaluate("()=>!!route&&!!window.planPend"):break
            await pg.wait_for_timeout(250)
        await pg.evaluate("()=>{$('dlmap').disabled=false;$('dlmap').onclick()}");await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{$('dlroute').disabled=false;$('dlroute').onclick()}");await pg.wait_for_timeout(500)
        r=await pg.evaluate("()=>({ps:window.__ps,ft:window.__ft})")
        t('planer „Pobierz mapę trasy” i „Pobierz trasę offline”: też prośba (gdy pamięci trwałej brak)',r['ps']==3 and r['ft']>=2,r)
        await pg.evaluate(STUB,True)
        await pg.evaluate("()=>{$('dlroute').disabled=false;$('dlroute').onclick()}");await pg.wait_for_timeout(500)
        t('pamięć trwała już jest – bez prośby',await pg.evaluate("()=>window.__ps")==0)
        await pg.evaluate("()=>{Object.defineProperty(navigator,'storage',{value:undefined,configurable:true});askPersist();$('dlroute').disabled=false;$('dlroute').onclick()}");await pg.wait_for_timeout(400)
        err=[l for l in logs if 'pageerror' in l]
        t('przeglądarka bez navigator.storage – bez błędów',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
