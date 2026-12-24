# Wersja 497: jedna godzina przyjazdu – dolny pasek, „ile do celu” i „czy zdążymy” podają tę samą minutę (zaokrągloną), także gdy przyjazd
# wypada w drugiej połowie minuty (dotąd pasek i „ile do celu” – minutę wcześniej)
import asyncio,sys,os,json,re,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v497.html');VER=os.environ.get('VER','wersja 497')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def say(pg,txt):
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt);await pg.wait_for_timeout(400)
    return await pg.evaluate("()=>window.__sp.slice()")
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
        t('jazda do celu',ok)
        await pg.evaluate("()=>{window.__rr0=routeRem;routeRem=(R,x)=>window.__fix!=null?Math.max(0,(window.__fix-Date.now())/1000):window.__rr0(R,x)}")
        T0=(datetime.datetime.now()+datetime.timedelta(minutes=30)).replace(second=0,microsecond=0)
        for off in (40,15,55,-20):
            await pg.evaluate("(x)=>{window.__fix=x}",int((T0.timestamp()+off)*1000))
            r=await pg.evaluate("()=>{barTrip();return {bar:$('bsub').textContent,eta:etaText()}}")
            sp=await say(pg,f'czy zdążymy na {T0.hour}:{T0.minute:02d}')
            mb=re.search(r'przyjazd (\d\d:\d\d)',r['bar']);me=re.search(r'Przyjazd o (\d\d:\d\d)',r['eta'] or '');mv=re.search(r'około (\d\d:\d\d)',sp[0] if sp else '')
            exp=(T0+datetime.timedelta(seconds=off+30)).replace(second=0).strftime('%H:%M')   # zaokrąglenie do minuty
            vals=[x.group(1) if x else None for x in (mb,me,mv)]
            t(f'przyjazd {off:+d} s od pełnej minuty – pasek, „ile do celu” i „czy zdążymy”: ta sama minuta {exp}',vals==[exp,exp,exp],(vals,exp,r,sp))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
