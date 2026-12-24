# Wersja 493: planer – godzina wyjazdu z planu minęła: trasa i prognoza od teraz (rxRefresh, co 30 s przy otwartym planerze);
# „Przyjazd na godzinę” – wyjazd policzony od nowa; bez ponownego liczenia, gdy godzina jeszcze nie minęła
import asyncio,sys,os,json,re,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v493.html');VER=os.environ.get('VER','wersja 493')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
def dstr(d):return d.strftime('%Y-%m-%dT%H:%M')
SET="([id,v])=>{const e=$(id);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))}"
# „minęło”: pole i planRoute.dt cofnięte o 5 min (bez zdarzeń – jak upływ czasu)
PAST="(v)=>{$('dep').value=v;planRoute.dt=new Date(Date.now()-5*60000);window.__seq=planRoute.seq}"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!route&&!!window.planPend&&$('rinfo').textContent.includes('Trasa')",20000)
        d=(datetime.datetime.now()+datetime.timedelta(minutes=40)).replace(second=0,microsecond=0)
        await pg.evaluate(SET,['dep',dstr(d)])
        ok=ok and await until(pg,"()=>planRoute.dt instanceof Date&&$('rinfo').textContent.startsWith('Prognoza na ')",20000)
        s0=await pg.evaluate("()=>planRoute.seq");await pg.evaluate("()=>{rxRefresh();rxRefresh()}");await pg.wait_for_timeout(1500)
        s1=await pg.evaluate("()=>planRoute.seq")
        t('godzina wyjazdu przed nami – bez ponownego liczenia',ok and s0==s1,(ok,s0,s1))
        past=(datetime.datetime.now()-datetime.timedelta(minutes=5)).replace(second=0,microsecond=0)
        await pg.evaluate(PAST,dstr(past));await pg.evaluate("()=>rxRefresh()")
        ok=await until(pg,"()=>!(planRoute.dt instanceof Date)&&$('rinfo').textContent.startsWith('Trasa:')&&!!window.planPend",20000)
        t('godzina wyjazdu minęła – trasa od teraz („Trasa: …”, bez „Prognoza na …”)',ok,await pg.evaluate("()=>$('rinfo').textContent"))
        await pg.evaluate(SET,['dep',dstr(d)])
        await until(pg,"()=>planRoute.dt instanceof Date&&$('rinfo').textContent.startsWith('Prognoza na ')",20000)
        await pg.evaluate(PAST,dstr(past))
        ok=await until(pg,"()=>!(planRoute.dt instanceof Date)&&$('rinfo').textContent.startsWith('Trasa:')",40000)
        t('… także samo, co 30 s przy otwartym planerze',ok)
        await pg.evaluate(SET,['dep',''])
        a=(datetime.datetime.now()+datetime.timedelta(minutes=75)).replace(second=0,microsecond=0)
        await pg.evaluate(SET,['arrBy',dstr(a)])
        ok=await until(pg,"()=>planRoute.dt instanceof Date&&$('rinfo').textContent.startsWith('Wyjedź o ')",20000)
        await pg.evaluate("()=>{planRoute.dt=new Date(Date.now()-2*60000);window.__seq=planRoute.seq;rxRefresh()}")
        ok=ok and await until(pg,"()=>planRoute.seq>window.__seq&&planRoute.dt instanceof Date&&planRoute.dt.getTime()>Date.now()&&$('rinfo').textContent.startsWith('Wyjedź o ')",20000)
        s0=await pg.evaluate("()=>planRoute.seq");await pg.evaluate("()=>{rxRefresh();rxRefresh()}");await pg.wait_for_timeout(1500)
        s1=await pg.evaluate("()=>planRoute.seq")
        t('„Przyjazd na godzinę” – wyjazd policzony od nowa (nadal przed nami), potem bez kolejnych przeliczeń',ok and s0==s1,(ok,s0,s1))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
