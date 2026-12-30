# Wersja 508: wznowienie trasy po odświeżeniu strony – także godzina celu: zapis w „resume” (z ostrzegania i z „Przyjazd na godzinę”),
# „Wznowić trasę?” z „· na HH:MM”, po „Wznów” godzina celu wraca (ostrzeganie, „czy zdążymy”)
import asyncio,sys,os,json,re,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v508.html');VER=os.environ.get('VER','wersja 508')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def ready(pg):
    await pg.wait_for_function("()=>{try{return typeof gpsOk!=='undefined'&&typeof onPos==='function'}catch(e){return false}}",timeout=20000)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!route&&!!window.planPend&&$('rinfo').textContent.includes('Trasa')",20000)
        await fix(pg,51.1079,17.0385,30,0);await pg.evaluate("()=>{try{voiceGo.stop()}catch(e){}$('go').click()}");await pg.wait_for_timeout(1500)
        ok=ok and await until(pg,"()=>!!route&&!window.planPend&&!window.planMap&&!window.preview",10000)
        G=(datetime.datetime.now()+datetime.timedelta(minutes=50)).replace(second=0,microsecond=0)
        await pg.evaluate("(x)=>{window.arrGoal={t:x,lat:endPt.lat,lon:endPt.lon,w:null};arrChk()}",int(G.timestamp()*1000))
        r=await pg.evaluate("()=>JSON.parse(localStorage.getItem('resume')||'null')")
        t('godzina celu w zapisie trasy do wznowienia (po pierwszym sprawdzeniu ostrzegania)',ok and bool(r) and bool(r.get('goal')) and r['goal']['t']==int(G.timestamp()*1000),r)
        await pg.evaluate("()=>{window.arrGoal=null;const p=x=>String(x).padStart(2,'0'),d=new Date(Date.now()+70*60000);$('arrBy').value=d.getFullYear()+'-'+p(d.getMonth()+1)+'-'+p(d.getDate())+'T'+p(d.getHours())+':'+p(d.getMinutes());saveResume()}")
        r2=await pg.evaluate("()=>JSON.parse(localStorage.getItem('resume')||'null')")
        t('… także z „Przyjazd na godzinę” (zanim sprawdzi ją ostrzeganie)',bool(r2) and bool(r2.get('goal')) and r2['goal']['t']>int(G.timestamp()*1000),r2)
        await pg.evaluate("(x)=>{const r=JSON.parse(localStorage.getItem('resume'));r.goal.t=x;localStorage.setItem('resume',JSON.stringify(r));saveResume=()=>{}}",int(G.timestamp()*1000))   # spóźnione wyznaczenie trasy (np. po „Jedź” przy obciążonym komputerze) nie nadpisze już zapisu przed odświeżeniem
        # odświeżenie strony – „Wznowić trasę?” z godziną
        await pg.evaluate("()=>{window.__ts=[]}")
        await pg.goto(ORIGIN,wait_until='load');await ready(pg)
        await pg.evaluate("()=>{const e=evToast;evToast=function(a,b,c){(window.__ts=window.__ts||[]).push([a,b,(c||[]).map(x=>x[0])]);return e.apply(this,arguments)}}")
        await pg.evaluate("()=>{try{localStorage.setItem('wxMap','false')}catch(e){}}")
        ok=await until(pg,"()=>(window.__ts||[]).some(x=>/Wznowić trasę/.test(x[0]))",30000)
        q=await pg.evaluate("()=>(window.__ts||[]).filter(x=>/Wznowić trasę/.test(x[0]))[0]")
        t('po odświeżeniu: „Wznowić trasę?” – „Do: … · na HH:MM”',ok and bool(q) and q[1].endswith(' · na '+G.strftime('%H:%M')) and q[2]==['Wznów','Nie'],q)
        await fix(pg,51.1079,17.0385,30,0)
        await pg.evaluate("()=>{const b=[...$('evB').children].find(x=>x.textContent==='Wznów');if(b)b.click()}")
        ok=await until(pg,"()=>!!route&&!!endPt&&!window.planPend",25000)
        await pg.wait_for_timeout(800)
        g=await pg.evaluate("()=>window.arrGoal&&{t:window.arrGoal.t,w:window.arrGoal.w}")
        t('po „Wznów” – godzina celu wraca (do ostrzegania)',ok and bool(g) and g['t']==int(G.timestamp()*1000),(ok,g))
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await pg.evaluate("()=>{window.__sp=[];window.voiceCmd('czy zdążymy')}");await pg.wait_for_timeout(500)
        sp=await pg.evaluate("()=>window.__sp.slice()")
        t('„czy zdążymy” po wznowieniu – według tej godziny',len(sp)==1 and sp[0].startswith('Zdążymy na '+G.strftime('%H:%M')),sp)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
