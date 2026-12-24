# Wersja 498: „ile do celu” w jeździe z godziną celu – zapas, spóźnienie albo „na styk”; bez godziny celu i dla innego celu – po staremu
import asyncio,sys,os,json,re,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v498.html');VER=os.environ.get('VER','wersja 498')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def say(pg,txt):
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt);await pg.wait_for_timeout(400)
    return await pg.evaluate("()=>window.__sp.slice()")
GOAL="(m)=>{const e=Math.round((Date.now()+routeRem(route)*1000)/60000)*60000;window.arrGoal={t:e+m*60000,lat:endPt.lat,lon:endPt.lon,w:0}}"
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
        sp=await say(pg,'ile do celu')
        t('bez godziny celu – po staremu („… Przyjazd o HH:MM.”)',ok and bool(sp) and bool(re.search(r'\. Przyjazd o \d\d:\d\d\.$',sp[0])),(ok,sp))
        await pg.evaluate(GOAL,10)
        sp=await say(pg,'ile do celu')
        t('cel 10 min po przyjeździe – „Przyjazd o HH:MM – 10 minut przed czasem.”',bool(sp) and bool(re.search(r'\. Przyjazd o \d\d:\d\d – 10 minut przed czasem\.$',sp[0])),sp)
        await pg.evaluate(GOAL,-6)
        sp=await say(pg,'ile do celu')
        t('cel 6 min przed przyjazdem – „… – 6 minut po czasie.”',bool(sp) and bool(re.search(r'\. Przyjazd o \d\d:\d\d – 6 minut po czasie\.$',sp[0])),sp)
        await pg.evaluate(GOAL,0)
        sp=await say(pg,'ile do celu')
        t('cel o godzinie przyjazdu – „… – na styk.”',bool(sp) and bool(re.search(r'\. Przyjazd o \d\d:\d\d – na styk\.$',sp[0])),sp)
        await pg.evaluate(GOAL,75)
        sp=await say(pg,'ile do celu')
        t('cel 75 min po – „… – godzinę i 15 minut przed czasem.”',bool(sp) and bool(re.search(r' – godzinę i 15 minut przed czasem\.$',sp[0])),sp)
        await pg.evaluate("()=>{window.arrGoal.lat+=0.1}")
        sp=await say(pg,'ile do celu')
        t('godzina dla innego celu – bez dopisku',bool(sp) and bool(re.search(r'\. Przyjazd o \d\d:\d\d\.$',sp[0])),sp)
        await pg.evaluate("()=>{window.arrGoal=null}")
        h,m=await pg.evaluate("()=>{const d=new Date(Math.round((Date.now()+routeRem(route)*1000)/60000)*60000+12*60000);return [d.getHours(),d.getMinutes()]}")
        await say(pg,f'chcę być na {h}:{m:02d}')
        sp=await say(pg,'ile do celu')
        t('godzina z „chcę być na …” – „… – 12 minut przed czasem.”',bool(sp) and bool(re.search(r' – 1[123] minut przed czasem\.$',sp[0])),sp)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
