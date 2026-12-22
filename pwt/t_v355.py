# Wersja 355: pierwsze uruchomienie, przeglądarka jeszcze nie pytała o lokalizację – GPS (i prośba o dostęp) dopiero po „Rozumiem”, z wyjaśnieniem
# nad przyciskiem; ekran ładowania nie zasłania „Zanim ruszysz”; gdy dostęp już jest albo to kolejne uruchomienie – GPS od razu, bez wyjaśnienia
import asyncio,sys,os
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v355.html');VER=os.environ.get('VER','wersja 355')
def stub(state):
    return """(()=>{window.__gw=0;try{const q=navigator.permissions.query.bind(navigator.permissions);navigator.permissions.query=d=>d&&d.name==='geolocation'?Promise.resolve({state:'%s'}):q(d)}catch(e){}
  try{const g=navigator.geolocation,w=g.watchPosition.bind(g);g.watchPosition=function(){window.__gw++;return w.apply(null,arguments)}}catch(e){}})()"""%state
ST="()=>({gw:window.__gw,intro:getComputedStyle($('intro')).display!=='none',loc:!$('introLoc').hidden&&getComputedStyle($('introLoc')).display!=='none',locTxt:$('introLoc').textContent,splash:!!$('splash')&&!$('splash').classList.contains('out')&&getComputedStyle($('splash')).visibility!=='hidden',watch:watchId!=null})"
async def run(p,t,state,first,label):
    ls={'wxMap':'false','xhint':'true','intro1':None if first else '1'}
    b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls=ls)
    await pg.context.add_init_script(stub(state))
    await pg.evaluate("()=>{try{if(%s)localStorage.removeItem('intro1')}catch(e){}}"%('true' if first else 'false'))
    await pg.reload();await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
    await pg.wait_for_timeout(2200)
    r=await pg.evaluate(ST)
    return b,pg,logs,r
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs,r=await run(p,t,'prompt',True,'')
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        t('pierwsze uruchomienie, bez zgody na lokalizację: GPS jeszcze nie włączony, „Zanim ruszysz” z wyjaśnieniem o prośbie',r['intro'] and r['loc'] and r['gw']==0 and not r['watch'] and 'lokalizacji' in r['locTxt'],r)
        t('… ekran ładowania nie zasłania „Zanim ruszysz” (po ok. 2 s)',not r['splash'],r)
        await pg.click('#introOk');await pg.wait_for_timeout(800)
        r=await pg.evaluate(ST)
        t('po „Rozumiem”: GPS włączony (prośba o lokalizację po dotknięciu), wyjaśnienie schowane',not r['intro'] and r['gw']>=1 and r['watch'] and not r['loc'],r)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (1)',not err,err[:3]);await b.close()
        b,pg,logs,r=await run(p,t,'granted',True,'')
        t('pierwsze uruchomienie, dostęp do lokalizacji już jest: GPS od razu, bez wyjaśnienia',r['intro'] and not r['loc'] and r['gw']>=1 and r['watch'],r)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (2)',not err,err[:3]);await b.close()
        b,pg,logs,r=await run(p,t,'prompt',False,'')
        t('kolejne uruchomienie (bez „Zanim ruszysz”): GPS od razu, jak dotąd',not r['intro'] and r['gw']>=1 and r['watch'],r)
        err=[l for l in logs if 'pageerror' in l];t('bez błędów strony (3)',not err,err[:3]);await b.close()
    t.end()
asyncio.run(main())
