# Wersja 518: komunikat na mecie z godziną celu – „Dojechaliśmy do celu – 8 minut przed czasem…”, „– 6 minut po czasie”, „– na czas”;
# bez godziny celu – jak dotąd
import asyncio,sys,os,json,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v518.html');VER=os.environ.get('VER','wersja 518')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
ARR="(m)=>{for(const k in spoken)delete spoken[k];window.__sp=[];window.arrGoal=m==null?null:{t:Date.now()+m*60000,lat:endPt.lat,lon:endPt.lon,w:0};arriveSay();return window.__sp.slice()}"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!route&&!!window.planPend&&$('rinfo').textContent.includes('Trasa')",20000)
        await fix(pg,51.1079,17.0385,30,0);await pg.evaluate("()=>{try{voiceGo.stop()}catch(e){}$('go').click()}");await pg.wait_for_timeout(1500)
        ok=ok and await until(pg,"()=>!!route&&!window.planPend&&!window.planMap&&!window.preview",10000)
        await pg.evaluate("()=>{clips.arrive=null}")
        sp=await pg.evaluate(ARR,None)
        t('bez godziny celu – „Dojechaliśmy do celu…” jak dotąd',ok and len(sp)==1 and sp[0].startswith('Dojechaliśmy do celu') and 'czasem' not in sp[0] and 'czasie' not in sp[0] and 'na czas' not in sp[0],(ok,sp))
        sp=await pg.evaluate(ARR,8)
        t('8 min przed czasem – „Dojechaliśmy do celu – 8 minut przed czasem…”',len(sp)==1 and bool(re.match(r'^Dojechaliśmy do celu – 8 minut przed czasem(\.| \.|\. Cel jest )',sp[0])),sp)
        sp=await pg.evaluate(ARR,-6)
        t('6 min po czasie – „… – 6 minut po czasie…”',len(sp)==1 and sp[0].startswith('Dojechaliśmy do celu – 6 minut po czasie'),sp)
        sp=await pg.evaluate(ARR,0)
        t('na czas – „… – na czas…”',len(sp)==1 and sp[0].startswith('Dojechaliśmy do celu – na czas'),sp)
        sp=await pg.evaluate(ARR,-1)
        t('minuta po – „… – na czas…”',len(sp)==1 and sp[0].startswith('Dojechaliśmy do celu – na czas'),sp)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
