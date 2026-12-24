# Wersja 501: „czy zdążymy?”, „czy się spóźnimy?”, „ile mamy zapasu?” bez godziny – w jeździe według godziny celu („Przyjazd na godzinę”
# albo „chcę być na …”), w planerze według „Przyjazd na godzinę”; bez godziny – podpowiedź; pytanie o pociąg na przejeździe bez zmian
import asyncio,sys,os,json,re,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v501.html');VER=os.environ.get('VER','wersja 501')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
NONE='Nie ma ustawionej godziny przyjazdu. Powiedz na przykład: chcę być na 8:00.'
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def say(pg,txt):
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt)
    await until(pg,"()=>window.__sp.length>0",15000);await pg.wait_for_timeout(200);return await pg.evaluate("()=>window.__sp.slice()")
SET="([id,v])=>{const e=$(id);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))}"
def dstr(d):return d.strftime('%Y-%m-%dT%H:%M')
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        sp=await say(pg,'czy zdążymy')
        t('bez trasy i bez godziny – podpowiedź',sp==[NONE],sp)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!route&&!!window.planPend&&$('rinfo').textContent.includes('Trasa')",20000)
        sp=await say(pg,'czy zdążę na czas')
        t('planer bez „Przyjazd na godzinę” – podpowiedź',ok and sp==[NONE],sp)
        a=(datetime.datetime.now()+datetime.timedelta(minutes=75)).replace(second=0,microsecond=0);ah=a.strftime('%H:%M')
        await pg.evaluate(SET,['arrBy',dstr(a)])
        ok=await until(pg,"()=>planRoute.dt instanceof Date&&$('rinfo').textContent.startsWith('Wyjedź o ')",20000)
        dh=await pg.evaluate("()=>planRoute.dt.toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'})")
        sp=await say(pg,'czy zdążę')
        t('planer z „Przyjazd na godzinę” – „Zdążysz, jeśli wyjedziesz o … – na … z pięciominutowym zapasem.”',ok and sp==[f'Zdążysz, jeśli wyjedziesz o {dh} – na {ah} z pięciominutowym zapasem.'],(sp,dh,ah))
        a2=(datetime.datetime.now()+datetime.timedelta(minutes=8)).replace(second=0,microsecond=0)
        await pg.evaluate(SET,['arrBy',dstr(a2)])
        ok=await until(pg,"()=>$('rinfo').textContent.startsWith('Nie zdążysz')",20000)
        sp=await say(pg,'czy się spóźnię')
        t('planer, za mało czasu – „Nie zdążysz na … – wyjeżdżając teraz, dojedziesz około ….”',ok and len(sp)==1 and bool(re.match(r'^Nie zdążysz na '+a2.strftime('%H:%M')+r' – wyjeżdżając teraz, dojedziesz około \d\d:\d\d\.$',sp[0])),sp)
        await pg.evaluate(SET,['arrBy',dstr(a)])
        await until(pg,"()=>planRoute.dt instanceof Date&&$('rinfo').textContent.startsWith('Wyjedź o ')",20000)
        await fix(pg,51.1079,17.0385,30,0);await pg.evaluate("()=>{try{voiceGo.stop()}catch(e){}$('go').click()}");await pg.wait_for_timeout(1500)
        ok=await until(pg,"()=>!!route&&!window.planPend&&!window.planMap&&!window.preview",10000)
        sp=await say(pg,'czy zdążymy')
        t('jazda z „Przyjazd na godzinę” – „Zdążymy na … – na miejscu będziemy około …, … przed czasem.”',ok and len(sp)==1 and bool(re.match(r'^Zdążymy na '+ah+r' – na miejscu będziemy około \d\d:\d\d, .+ przed czasem\.$',sp[0])),(ok,sp))
        h,m=await pg.evaluate("()=>{const d=new Date(Math.round((Date.now()+routeRem(route)*1000)/60000)*60000-7*60000);return [d.getHours(),d.getMinutes()]}")
        await say(pg,f'chcę być na {h}:{m:02d}')
        sp=await say(pg,'czy się spóźnimy')
        t('po „chcę być na …” (7 min za wcześnie) – „Nie zdążymy na … – …, 7 minut po czasie.”',len(sp)==1 and bool(re.match(rf'^Nie zdążymy na {h:02d}:{m:02d} – na miejscu będziemy około \d\d:\d\d, 7 minut po czasie\.$',sp[0])),sp)
        sp=await say(pg,'ile mamy zapasu')
        t('„ile mamy zapasu” – ta sama odpowiedź',len(sp)==1 and sp[0].startswith(f'Nie zdążymy na {h:02d}:{m:02d}'),sp)
        sp=await say(pg,'czy zdążę przed pociągiem')
        t('„czy zdążę przed pociągiem” – nadal o przejeździe',len(sp)==1 and not sp[0].startswith(('Zdążymy','Nie zdążymy','Będzie na styk','Nie ma ustawionej')),sp)
        await pg.evaluate("()=>{window.arrGoal=null;$('arrBy').value=''}")
        sp=await say(pg,'czy zdążymy')
        t('jazda bez godziny celu – podpowiedź',sp==[NONE],sp)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
