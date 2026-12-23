# Wersja 415: nawyki liczą tylko rzeczywiste wyjazdy – podgląd bez „Jedź” i ponowne przeliczenia nie; „Jedź” i „jedziemy” tak (raz na cel)
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v415.html');VER=os.environ.get('VER','wersja 415')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
HB="()=>JSON.parse(localStorage.getItem('habits')||'[]').map(o=>[o.label,Object.values(o.h).reduce((a,b)=>a+b,0)])"
async def settle(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','habits':'[]'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Cel A',51.03,16.77])
        await settle(pg,"()=>!!route&&!rerouting&&!!document.querySelector('#altlist .alt')")
        await pg.evaluate("()=>{$('more').open=true}");await pg.click('#avMw');await pg.wait_for_timeout(200)
        await settle(pg,"()=>!rerouting&&$('rinfo').textContent.indexOf('Trasa:')>=0")
        await pg.wait_for_timeout(500)
        h=await pg.evaluate(HB)
        t('podgląd trasy i zmiana opcji – bez nawyku',h==[],h)
        await pg.click('#go');await settle(pg,"()=>getComputedStyle($('pick')).display==='none'&&!rerouting")
        h=await pg.evaluate(HB)
        t('„Jedź” – nawyk zapisany raz',h==[['Cel A, Wrocław',1]],h)
        await pg.evaluate("()=>{const al=route.along||0,q=routeAt(route,al+2500);pdAddStop({lat:q[0],lon:q[1]},'Orlen')}")
        await settle(pg,"()=>viaList.length===1&&!rerouting")
        await pg.evaluate("()=>planRoute()");await settle(pg,"()=>!rerouting")
        h=await pg.evaluate(HB)
        t('ponowne przeliczenie tej samej trasy – nawyk bez zmian',h==[['Cel A, Wrocław',1]],h)
        await pg.evaluate("()=>{$('closeNav').click()}");await pg.wait_for_timeout(400)
        await pg.evaluate(SUG,['Cel B',51.12,17.0])
        await settle(pg,"()=>!!route&&!rerouting&&!!document.querySelector('#altlist .alt')")
        h=await pg.evaluate(HB)
        t('drugi podgląd – bez nawyku',h==[['Cel A, Wrocław',1]],h)
        await pg.evaluate("()=>window.voiceCmd('jedziemy')");await pg.wait_for_timeout(500)
        h=await pg.evaluate(HB)
        t('„jedziemy” z podglądu – nawyk zapisany',sorted(h)==[['Cel A, Wrocław',1],['Cel B, Wrocław',1]],h)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
