# Wersja 421: zamknięcie planera, zanim trasa się policzy – liczona trasa porzucona (nie pojawia się po chwili); zamknięcie podglądu
# w trakcie przeliczania (np. po zmianie opcji) – spóźniony wynik nie przywraca trasy; „Zakończ” w trakcie wyznaczania – to samo
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v421.html');VER=os.environ.get('VER','wersja 421')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
SLOW="()=>{if(!window.__of)window.__of=fetchRoute;fetchRoute=async(...a)=>{await new Promise(r=>setTimeout(r,1500));return window.__of(...a)}}"
FAST="()=>{if(window.__of)fetchRoute=window.__of}"
ST="()=>({r:!!route,pend:!!window.planPend,pick:getComputedStyle($('pick')).display,cards:document.querySelectorAll('#altlist .alt').length})"
async def settle(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SLOW)
        await pg.evaluate(SUG,['Cel A',51.03,16.77]);await pg.wait_for_timeout(200)
        await pg.click('#pickx');await pg.wait_for_timeout(2500)
        r=await pg.evaluate(ST)
        t('zamknięcie planera w trakcie liczenia trasy – trasa się nie pojawia',r=={'r':False,'pend':False,'pick':'none','cards':0},r)
        await pg.evaluate(FAST)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Cel A',51.03,16.77])
        await settle(pg,"()=>!!route&&!rerouting&&$('rinfo').textContent.indexOf('Trasa:')>=0")
        await pg.evaluate(SLOW)
        await pg.evaluate("()=>{$('more').open=true}");await pg.click('#avToll');await pg.wait_for_timeout(200)
        await pg.click('#pickx');await pg.wait_for_timeout(2500)
        r=await pg.evaluate(ST)
        t('zamknięcie podglądu w trakcie przeliczania – spóźniony wynik nie przywraca trasy',r=={'r':False,'pend':False,'pick':'none','cards':0},r)
        await pg.evaluate(FAST)
        await pg.evaluate("()=>{showPlanner();F.to.el.value='Cel A';F.to.pt={lat:51.03,lon:16.77,label:'Cel A'}}");await pg.wait_for_timeout(200)
        await pg.evaluate(SLOW)
        await pg.evaluate("()=>{window.__gr=null;$('go').onclick().then(x=>{window.__gr=x})}");await pg.wait_for_timeout(200)
        await pg.evaluate("()=>{$('closeNav').click()}");await pg.wait_for_timeout(2500)
        r=await pg.evaluate("()=>({r:!!route,gr:window.__gr})")
        t('„Zakończ” w trakcie wyznaczania po „Jedź” – trasa się nie pojawia',r['r'] is False,r)
        await pg.evaluate(FAST)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(200)
        await pg.evaluate(SUG,['Cel A',51.03,16.77])
        ok=await settle(pg,"()=>!!route&&!rerouting&&$('rinfo').textContent.indexOf('Trasa:')>=0")
        await pg.click('#go');ok2=await settle(pg,"()=>getComputedStyle($('pick')).display==='none'&&!!route&&!rerouting")
        t('zwykły wybór celu i „Jedź” – działa',ok and ok2)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
