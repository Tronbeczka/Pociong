# Wersja 474: dolny pasek i „ile do celu” dla trasy z planera (przed „Jedź”) z godziną wyjazdu / przyjazdem na godzinę – przyjazd od godziny wyjazdu;
# bez godziny wyjazdu i w czasie jazdy – od teraz
import asyncio,sys,os,json,re,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v474.html');VER=os.environ.get('VER','wersja 474')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
SETD="(v)=>{const e=$('dep');e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))}"
BAR="()=>{const m=$('bsub').textContent.match(/przyjazd (\\d\\d:\\d\\d)/);return {sub:$('bsub').textContent,arr:m?m[1]:null}}"
EXP="(base)=>{const mins=Math.max(1,Math.round(routeRem(route,route.along||0)/60)),f=x=>new Date(x).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'});const b=base||Date.now();return [f(b+mins*60000-60000),f(b+mins*60000),f(b+mins*60000+60000)]}"
async def say(pg,txt,wait=400):
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>window.voiceCmd(x)",txt);await pg.wait_for_timeout(wait)
    return await pg.evaluate("()=>window.__sp.slice()")
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!route&&$('rinfo').textContent.indexOf('Trasa:')>=0&&window.planPend")
        await pg.evaluate("()=>$('pkMap').click()");await pg.wait_for_timeout(1200)
        r=await pg.evaluate(BAR);e=await pg.evaluate(EXP,0)
        t('trasa na mapie bez godziny wyjazdu – przyjazd od teraz (jak dotąd)',ok and r['arr'] in e,(ok,r,e))
        await pg.evaluate("()=>$('pkMapBack').click()");await pg.wait_for_timeout(400)
        D=(datetime.datetime.now()+datetime.timedelta(minutes=50)).replace(second=0,microsecond=0)
        await pg.evaluate(SETD,D.strftime('%Y-%m-%dT%H:%M'))
        ok=await until(pg,"()=>planRoute.dt instanceof Date&&$('rinfo').textContent.startsWith('Prognoza na ')&&window.planPend",20000)
        await pg.evaluate("()=>$('pkMap').click()");await pg.wait_for_timeout(1200)
        r=await pg.evaluate(BAR);e=await pg.evaluate(EXP,int(D.timestamp()*1000))
        t('trasa na mapie z wyjazdem za 50 min – przyjazd od godziny wyjazdu (dotąd od teraz)',ok and r['arr'] in e,(ok,r,e))
        sp=await say(pg,'ile do celu')
        t('„ile do celu” – „Przyjazd o …” też od godziny wyjazdu',len(sp)==1 and any(f'Przyjazd o {x}.' in sp[0] for x in e),(sp,e))
        await pg.evaluate("()=>$('pkMapBack').click()");await pg.wait_for_timeout(400)
        await pg.evaluate(SETD,'')
        await until(pg,"()=>!(planRoute.dt instanceof Date)&&$('rinfo').textContent.startsWith('Trasa:')",20000)
        await fix(pg,51.1079,17.0385,30,0);await pg.evaluate("()=>{try{voiceGo.stop()}catch(e){}$('go').click()}")
        for _ in range(4):await pg.wait_for_timeout(600);await fix(pg,51.1079,17.0385,30,0)
        ok=await until(pg,"()=>!!route&&!window.planPend&&!!nav",10000)
        r=await pg.evaluate(BAR);e=await pg.evaluate(EXP,0)
        t('w czasie jazdy – od teraz',ok and r['arr'] in e,(ok,r,e))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
