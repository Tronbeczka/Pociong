# Wersja 409: zmiana „Unikaj …” i godziny wyjazdu przy trasie widocznej w planerze – trasa liczy się od nowa (podgląd zostaje podglądem)
import asyncio,sys,os,json,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v409.html');VER=os.environ.get('VER','wersja 409')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
async def settle(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','opts':json.dumps({'mw':False,'toll':False,'x':False})})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Cel A',51.03,16.77])
        await settle(pg,"()=>!!route&&!rerouting&&$('rinfo').textContent.indexOf('Trasa:')>=0")
        await pg.evaluate("()=>{window.__pr=0;const o=planRoute;planRoute=function(){window.__pr++;return o.apply(this,arguments)};$('more').open=true}")
        await pg.click('#avMw');await pg.wait_for_timeout(200)
        ok=await settle(pg,"()=>window.__pr===1&&!!route&&$('rinfo').textContent.indexOf('Trasa:')>=0")
        r=await pg.evaluate("()=>({n:window.__pr,mw:opts.mw,pend:!!window.planPend})")
        t('„Unikaj autostrad” przy trasie w planerze – trasa od nowa, dalej podgląd',ok and r=={'n':1,'mw':True,'pend':True},r)
        dep=(datetime.datetime.now()+datetime.timedelta(hours=2)).strftime('%Y-%m-%dT%H:%M')
        await pg.evaluate("(v)=>{$('dep').value=v;$('dep').dispatchEvent(new Event('change'))}",dep)
        ok=await settle(pg,"()=>window.__pr===2&&!rerouting&&/^Prognoza na/.test($('rinfo').textContent)")
        r=await pg.evaluate("()=>({n:window.__pr,inf:$('rinfo').textContent.slice(0,30)})")
        t('zmiana godziny wyjazdu – trasa od nowa („Prognoza na …”)',ok,r)
        await pg.evaluate("()=>{$('dep').value='';$('pickx').click()}");await pg.wait_for_timeout(400)
        await pg.evaluate("()=>{showPlanner();$('more').open=true}");await pg.wait_for_timeout(300)
        n0=await pg.evaluate("()=>window.__pr")
        await pg.click('#avMw');await pg.wait_for_timeout(600)
        r=await pg.evaluate("()=>({n:window.__pr,mw:opts.mw,r:!!route})")
        t('bez trasy w planerze – sama zmiana opcji (bez liczenia trasy)',r=={'n':n0,'mw':False,'r':False},r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
