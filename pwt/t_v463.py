# Wersja 463: „Lista przejazdów” – przy przejeździe, który według statystyk z telefonu bywa zamknięty o tej porze, dopisek „bywa zamknięty o tej
# porze” (te same przejazdy co w zdaniu „… z nich bywa zamkniętych o tej porze”), także dla czytnika; inna godzina wyjazdu – według niej
import asyncio,sys,os,json,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v463.html');VER=os.environ.get('VER','wersja 463')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
STUB="""()=>{xStaticRoute=async P=>{const at=f=>P[Math.min(P.length-1,Math.floor(P.length*f))];
  return {elements:[.2,.6].map((f,i)=>{const a=at(f);return {type:'node',id:9700+i,lat:a[0],lon:a[1],tags:{railway:'level_crossing','crossing:barrier':'full',tracks:'2'}}}),full:true}}}"""
ROWS="()=>[...$('rxList').querySelectorAll('.rxr')].map(b=>[b.querySelector('.rt small').textContent,b.getAttribute('aria-label')])"
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def main():
    t=T()
    async with async_playwright() as p:
        now=datetime.datetime.now();hk=str((now.isoweekday()%7)*24+now.hour)   # jak hourKey: getDay()*24+godzina
        cs={'9701':{hk:3},'9700':{hk:1}}
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true','cstat':json.dumps(cs)})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        t('pora z testu zgodna z aplikacją',await pg.evaluate("()=>hourKey()")==hk,hk)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate(STUB)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!$('rxDet')&&$('rxList').querySelectorAll('.rxr').length===2")
        r=await pg.evaluate(ROWS);info=await pg.evaluate("()=>$('rxinfo').textContent")
        t('drugi przejazd (3× zamknięty o tej porze) – „bywa zamknięty o tej porze”, pierwszy (1×) – bez',ok and r[0][0]=='Przejazd kolejowy · 2 tory' and r[1][0]=='Przejazd kolejowy · 2 tory · bywa zamknięty o tej porze',(ok,r))
        t('… dla czytnika też',', bywa zamknięty o tej porze – najbliższe pociągi' in r[1][1] and 'bywa' not in r[0][1],r)
        t('… zgodnie ze zdaniem nad listą („1 z nich bywa zamknięty o tej porze” – dotąd „bywa zamkniętych”)','1 z nich bywa zamknięty o tej porze' in info,info)
        dep=(now+datetime.timedelta(days=1)).replace(hour=(now.hour+5)%24,minute=0,second=0,microsecond=0)
        await pg.evaluate("(v)=>{const e=$('dep');e.value=v;e.dispatchEvent(new Event('change',{bubbles:true}))}",dep.strftime('%Y-%m-%dT%H:%M'))
        ok=await until(pg,"()=>planRoute.dt instanceof Date&&!!$('rxDet')&&$('rxList').querySelectorAll('.rxr').length===2",20000)
        await pg.wait_for_timeout(500)
        r=await pg.evaluate(ROWS)
        t('wyjazd o innej porze (bez statystyk) – bez dopisku',ok and all('bywa' not in x[0] for x in r),(ok,r))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
