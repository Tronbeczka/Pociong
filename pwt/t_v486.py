# Wersja 486: głos – pytania „czy zdążymy na …”, „czy zdążę na 7 30”, „czy będziemy na miejscu przed 9”, „czy dojedziemy do 9:15”:
# bez celu – prośba o cel, w planerze – o której wyjechać (i „Przyjazd na godzinę”), w jeździe – czy zdążymy; pytania o pociąg na przejeździe bez zmian
import asyncio,sys,os,json,re,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v486.html');VER=os.environ.get('VER','wersja 486')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
async def say(pg,txt,wait=500):
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt);await pg.wait_for_timeout(wait)
    return await pg.evaluate("()=>window.__sp.slice()")
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
TG="(m)=>{const d=new Date(Date.now()+routeRem(route)*1000+m*60000);return [d.getHours(),d.getMinutes()]}"
ARR=r'^(Zdążymy – |Nie zdążymy – |Będzie na styk – |Jest już po )'
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        sp=await say(pg,'czy zdążymy na 8:00')
        t('bez celu – „Najpierw powiedz, dokąd jedziemy…”',sp==['Najpierw powiedz, dokąd jedziemy – wtedy policzę, o której wyjechać.'],sp)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!route&&!!window.planPend&&$('rinfo').textContent.includes('Trasa')",20000)
        d=datetime.datetime.now()+datetime.timedelta(minutes=70)
        sp=await say(pg,f'czy zdążę na {d.hour} {d.minute:02d}',300)
        await until(pg,"()=>window.__sp.length>0",15000);sp=await pg.evaluate("()=>window.__sp.slice()")
        arr=await pg.evaluate("()=>$('arrBy').value")
        t('w planerze „czy zdążę na H MM” – o której wyjechać i „Przyjazd na godzinę”',ok and bool(sp) and sp[0].startswith('Wyjedź ') and arr.endswith(f'T{d.hour:02d}:{d.minute:02d}'),(ok,sp,arr))
        await pg.evaluate("()=>{const e=$('arrBy');e.value='';e.dispatchEvent(new Event('change',{bubbles:true}))}")
        await until(pg,"()=>!(planRoute.dt instanceof Date)&&$('rinfo').textContent.startsWith('Trasa:')",20000)
        await fix(pg,51.1079,17.0385,30,0);await pg.evaluate("()=>{try{voiceGo.stop()}catch(e){}$('go').click()}");await pg.wait_for_timeout(1500)
        ok=await until(pg,"()=>!!route&&!window.planPend&&!window.planMap&&!window.preview",10000)
        h,m=await pg.evaluate(TG,10)
        sp=await say(pg,f'czy zdążymy na {h}:{m:02d}')
        t('w jeździe „czy zdążymy na …” (10 min po przyjeździe) – „Zdążymy – …, 10 minut przed czasem.”',ok and bool(sp) and bool(re.match(r'^Zdążymy – na miejscu będziemy około \d\d:\d\d, (9|10|11) minut przed czasem\.$',sp[0])),(ok,sp))
        h,m=await pg.evaluate(TG,-10)
        sp=await say(pg,f'czy dojedziemy do {h}:{m:02d}')
        t('„czy dojedziemy do …” (10 min przed przyjazdem) – „Nie zdążymy – …”',bool(sp) and sp[0].startswith('Nie zdążymy – na miejscu będziemy około '),sp)
        h,m=await pg.evaluate(TG,90)
        sp=await say(pg,f'czy będziemy na miejscu przed {h}')
        t('„czy będziemy na miejscu przed H” – odpowiedź o przyjeździe',bool(sp) and bool(re.match(ARR,sp[0])),sp)
        sp=await say(pg,'czy zdążę przed pociągiem')
        t('„czy zdążę przed pociągiem” – nadal odpowiedź o przejeździe (nie o godzinie przyjazdu)',bool(sp) and not re.match(ARR,sp[0]) and not sp[0].startswith('Nie rozumiem'),sp)
        sp=await say(pg,'czy będę czekać na przejeździe')
        t('„czy będę czekać na przejeździe” – też bez zmian',bool(sp) and not re.match(ARR,sp[0]) and not sp[0].startswith('Nie rozumiem'),sp)
        t('pomoc głosowa – „Czy zdążymy…” (od wersji 514 w grupie „Godzina wyjazdu i przyjazdu”)',await pg.evaluate("()=>{const g=VHELP[VHT.indexOf('Godzina wyjazdu i przyjazdu')]||VHELP[VHT.indexOf('W czasie jazdy')];return g.includes('Czy zdążymy?')||g.includes('Czy zdążymy na 8:00?')}"))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
