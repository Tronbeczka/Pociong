# Wersja 522: głos – „kiedy dojedziemy”, „o której dojedziemy”, „za ile dojedziemy”, „daleko jeszcze”, „godzina przyjazdu”, „jaka jest godzina
# przyjazdu”, „o której przyjazd” – jak „ile do celu” (dotąd „Nie rozumiem” albo obecna godzina); „która godzina” – nadal obecna godzina;
# „za ile będziemy na przejeździe” – jak „kiedy będę na przejeździe”
import asyncio,sys,os,json,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v522.html');VER=os.environ.get('VER','wersja 522')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def say(pg,txt):
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt);await pg.wait_for_timeout(500)
    return await pg.evaluate("()=>window.__sp.slice()")
ETA=r'^Do celu (zostało|został|zostały) .+\. Przyjazd o \d\d:\d\d'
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
        for ph in ['kiedy dojedziemy','o której dojedziemy','za ile dojedziemy','daleko jeszcze','godzina przyjazdu','jaka jest godzina przyjazdu','o której przyjazd','ile do celu']:
            sp=await say(pg,ph)
            t(f'„{ph}” – jak „ile do celu” („Do celu zostało … Przyjazd o …”)',len(sp)==1 and bool(re.match(ETA,sp[0])),sp)
        sp=await say(pg,'która godzina')
        t('„która godzina” – nadal obecna godzina („Jest HH:MM.”)',len(sp)==1 and bool(re.fullmatch(r'Jest \d\d:\d\d\.',sp[0])),sp)
        sp=await say(pg,'za ile będziemy na przejeździe')
        t('„za ile będziemy na przejeździe” – o przejeździe (nie o celu)',len(sp)==1 and not re.match(ETA,sp[0]) and not sp[0].startswith('Nie rozumiem'),sp)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
