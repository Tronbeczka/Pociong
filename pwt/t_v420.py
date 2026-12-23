# Wersja 420: podgląd trasy w planerze bez wskazówek nawigacji (ostrzeżenia o pociągach – tak); po „Jedź” wskazówki wracają
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v420.html');VER=os.environ.get('VER','wersja 420')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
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
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Cel A',51.03,16.77])
        await settle(pg,"()=>!!route&&!rerouting&&$('rinfo').textContent.indexOf('Trasa:')>=0")
        await pg.evaluate("()=>{window.__sp=[];say('n9test','Za 300 metrów skręć w prawo');say('lane9test','Zajmij lewy pas');say('t9test','Uwaga, pociąg')}")
        sp=await pg.evaluate("()=>window.__sp.slice()")
        t('podgląd w planerze: bez wskazówek nawigacji, ostrzeżenie o pociągu – tak',sp==['Uwaga, pociąg'],sp)
        await pg.click('#go');await settle(pg,"()=>getComputedStyle($('pick')).display==='none'&&!rerouting")
        await pg.evaluate("()=>{window.__sp=[];say('n8test','Za 300 metrów skręć w prawo')}")
        sp=await pg.evaluate("()=>window.__sp.slice()")
        t('po „Jedź” wskazówki nawigacji wracają',sp==['Za 300 metrów skręć w prawo'],sp)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
