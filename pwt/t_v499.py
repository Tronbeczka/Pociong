# Wersja 499: trasa liczona od nowa w otwartym planerze bez trasy – głosem („chcę być na …”, „wyjazd o …”) i zamianą startu z celem – jest
# podglądem: zamknięcie planera ją porzuca (dotąd zostawała jak trasa w czasie jazdy); „wyjazd o …” nie mówi już „Nie udało się wyznaczyć trasy”
import asyncio,sys,os,json,re,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v499.html');VER=os.environ.get('VER','wersja 499')
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def say(pg,txt):
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt)
    await until(pg,"()=>window.__sp.length>0",20000);await pg.wait_for_timeout(300);return await pg.evaluate("()=>window.__sp.slice()")
# planer otwarty, cel wpisany, bez trasy (np. po zamknięciu planera i ponownym otwarciu)
FRESH="()=>{if($('pick').style.display!=='none')$('pickx').click();clearRoute();showPlanner();F.to.el.value='Kąty Wrocławskie, Wrocław';F.to.pt={lat:51.03,lon:16.77,label:'Kąty Wrocławskie, Wrocław'};F.from.el.value='';F.from.pt=null;$('dep').value='';$('arrBy').value=''}"
ST="()=>({route:!!route,pend:!!window.planPend,pick:$('pick').style.display})"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        x=datetime.datetime.now()+datetime.timedelta(minutes=80)
        for phrase,name in [(f'chcę być na {x.hour}:{x.minute:02d}','„chcę być na …”'),(f'wyjazd o {x.hour}:{x.minute:02d}','„wyjazd o …”')]:
            await pg.evaluate(FRESH);await pg.wait_for_timeout(300)
            r0=await pg.evaluate(ST)
            sp=await say(pg,phrase)
            r1=await pg.evaluate(ST)
            t(name+' bez trasy – trasa wyznaczona jako podgląd (planer otwarty)',not r0['route'] and r1['route'] and r1['pend'] and r1['pick']!='none' and bool(sp) and not sp[0].startswith('Nie udało'),(r0,r1,sp))
            await pg.evaluate("()=>$('pickx').click()");await pg.wait_for_timeout(500)
            r2=await pg.evaluate(ST)
            t(name+' … zamknięcie planera – trasa porzucona (nie zostaje jak w czasie jazdy)',not r2['route'] and not r2['pend'],r2)
        # zamiana startu i celu bez trasy
        await pg.evaluate(FRESH);await pg.evaluate("()=>{F.from.el.value='Rynek, Wrocław';F.from.pt={lat:51.1101,lon:17.0322,label:'Rynek, Wrocław'}}");await pg.wait_for_timeout(300)
        await pg.evaluate("()=>$('swapAB').click()")
        ok=await until(pg,"()=>!!route&&$('rinfo').textContent.length>0",20000)
        r1=await pg.evaluate(ST)
        t('zamiana A↔B bez trasy – podgląd trasy',ok and r1['route'] and r1['pend'],r1)
        await pg.evaluate("()=>$('pickx').click()");await pg.wait_for_timeout(500)
        r2=await pg.evaluate(ST)
        t('… zamknięcie planera – trasa porzucona',not r2['route'] and not r2['pend'],r2)
        # „Porównaj godziny wyjazdu” – wybór godziny przy podglądzie trasy (prognoza ruchu podstawiona)
        await pg.evaluate("()=>{F.from.el.value='';F.from.pt=null;showPlanner();showSug([{title:'Kąty Wrocławskie',sub:'Wrocław',label:'Kąty Wrocławskie, Wrocław',lat:51.03,lon:16.77}],'to');$('sug').firstChild.click()}")
        ok=await until(pg,"()=>!!route&&!!window.planPend&&$('rinfo').textContent.includes('Trasa')",20000)
        await pg.evaluate("()=>{window.__fr0=fetchRoute;fetchRoute=async function(){const r=await window.__fr0.apply(this,arguments);if(r)r.traffic=true;return r};$('cmpdep').click()}")
        ok=ok and await until(pg,"()=>$('depcmp').querySelectorAll('button').length>=6",30000)
        await pg.evaluate("()=>{fetchRoute=window.__fr0;const L=$('depcmp').querySelectorAll('button');if(L[1])L[1].click()}")
        ok=ok and await until(pg,"()=>planRoute.dt instanceof Date&&$('rinfo').textContent.startsWith('Prognoza na ')",20000)
        r1=await pg.evaluate(ST)
        t('„Porównaj godziny wyjazdu” – wybór godziny: trasa nadal podglądem',ok and r1['route'] and r1['pend'],(ok,r1))
        await pg.evaluate("()=>$('pickx').click()");await pg.wait_for_timeout(500)
        r2=await pg.evaluate(ST)
        t('… zamknięcie planera – trasa porzucona',not r2['route'] and not r2['pend'],r2)
        # podgląd trasy z wybranego startu (bez GPS) – polecenie głosowe nie zmienia go w podgląd planera (zamknięcie planera nie porzuca podglądu)
        await pg.evaluate("()=>{if($('pick').style.display!=='none')$('pickx').click();clearRoute();F.from.pt={lat:51.1079,lon:17.0385,label:'Start'};F.from.el.value='Start';F.to.pt={lat:51.03,lon:16.77,label:'Cel'};F.to.el.value='Cel';$('dep').value='';$('arrBy').value='';$('pick').style.display='flex';$('go').click()}")
        ok=await until(pg,"()=>!!window.preview&&!!route",20000)
        y=datetime.datetime.now()+datetime.timedelta(minutes=50)
        sp=await say(pg,f'wyjazd o {y.hour}:{y.minute:02d}')
        r1=await pg.evaluate("()=>({route:!!route,pend:!!window.planPend,pv:!!window.preview,pick:$('pick').style.display})")
        t('podgląd z wybranego startu – „wyjazd o …” liczy trasę (nie „Nie udało się”), bez podglądu planera (planPend)',ok and bool(sp) and sp[0].startswith('Wyjazd o ') and r1['route'] and r1['pv'] and not r1['pend'],(ok,sp,r1))
        await pg.evaluate("()=>$('pickx').click()");await pg.wait_for_timeout(500)
        r2=await pg.evaluate("()=>({route:!!route,pend:!!window.planPend,pv:!!window.preview,pick:$('pick').style.display})")
        t('… zamknięcie planera – podgląd zostaje (jak dotąd), bez podglądu przy schowanym planerze',r2['route'] and r2['pv'] and not r2['pend'],r2)
        await pg.evaluate("()=>{try{$('closeNav').click()}catch(e){}F.from.pt=null;F.from.el.value=''}");await pg.wait_for_timeout(500)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
