# Wersja 465: „Przed nami” – przy przejeździe, który według statystyk z telefonu bywa zamknięty o tej porze, dopisek „bywa zamknięty o tej porze”
# po rodzaju zabezpieczenia i godzinie; inne przejazdy – bez dopisku
import asyncio,sys,os,json,re,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v465.html');VER=os.environ.get('VER','wersja 465')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
STUB="""()=>{xStaticRoute=async P=>{const X=window.__xy;
  return {elements:X?[0,1].map(i=>({type:'node',id:9900+i,lat:X[i][0],lon:X[i][1],tags:{railway:'level_crossing','crossing:barrier':'full'}})):[],full:true}}}"""
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def main():
    t=T()
    async with async_playwright() as p:
        now=datetime.datetime.now();hk=str((now.isoweekday()%7)*24+now.hour)
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','cstat':json.dumps({'9901':{hk:4},'9900':{hk:1}})})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate(STUB)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        await until(pg,"()=>!!route&&!rerouting&&Array.isArray(route.xs)&&$('rinfo').textContent.indexOf('Trasa:')>=0")
        await pg.evaluate("()=>{window.__xy=[routeAt(route,route.len*.25),routeAt(route,route.len*.6)];$('pickx').click()}");await pg.wait_for_timeout(500)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!$('rxDet')&&$('rxList').querySelectorAll('.rxr').length===2")
        await fix(pg,51.1079,17.0385,30,0);await pg.wait_for_timeout(200)
        await pg.evaluate("()=>{try{voiceGo.stop()}catch(e){}$('go').click()}")
        for _ in range(4):await pg.wait_for_timeout(700);await fix(pg,51.1079,17.0385,30,0)
        ok=ok and await until(pg,"()=>!!route&&!!nav&&!window.planPend&&$('pick').style.display==='none'",15000)
        await pg.evaluate("()=>{stepListOpen()}");await pg.wait_for_timeout(400)
        sl=await pg.evaluate("()=>[...$('stepList').querySelectorAll('.slL > .x')].map(x=>x.querySelector('.slT small').textContent)")
        t('„Przed nami”: drugi przejazd (4× zamknięty o tej porze) – „z zaporami · ok. HH:MM · bywa zamknięty o tej porze”',ok and len(sl)==2 and re.fullmatch(r'z zaporami · ok\. \d\d:\d\d · bywa zamknięty o tej porze',sl[1]) is not None,(ok,sl))
        t('… pierwszy (1×) – bez dopisku',len(sl)==2 and re.fullmatch(r'z zaporami · ok\. \d\d:\d\d',sl[0]) is not None,sl)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
