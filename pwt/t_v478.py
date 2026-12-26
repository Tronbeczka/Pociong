# Wersja 478: głos – „chcę być na HH:MM” / „przyjazd na HH:MM”: bez celu, z celem (wyjedź o …), za mało czasu (nie zdążysz), minuta z dwukropkiem
# zamienionym na spację, godzina miniona – jutro, w jeździe; pomoc głosowa
import asyncio,sys,os,json,re,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v478.html');VER=os.environ.get('VER','wersja 478')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
async def say(pg,txt,wait=4000):
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt)
    for _ in range(wait//200):
        await pg.wait_for_timeout(200)
        sp=await pg.evaluate("()=>window.__sp.slice()")
        if sp:break
    await pg.wait_for_timeout(300)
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
        sp=await say(pg,'chcę być na 8:00',1500)
        t('bez celu – „Najpierw powiedz, dokąd jedziemy…”',sp==['Najpierw powiedz, dokąd jedziemy – wtedy policzę, o której wyjechać.'],sp)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!route&&$('rinfo').textContent.indexOf('Trasa:')>=0&&window.planPend")
        A=(datetime.datetime.now()+datetime.timedelta(minutes=70)).replace(second=0,microsecond=0)
        sp=await say(pg,'Chcę być na '+A.strftime('%-H:%M')+'.')   # jak z rozpoznawania mowy (z kropką)
        dt=await pg.evaluate("()=>planRoute.dt instanceof Date?planRoute.dt.toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'}):null")
        t('z celem: „Wyjedź o HH:MM, żeby być na HH:MM – z pięciominutowym zapasem.”, pole przyjazdu ustawione',ok and dt is not None and sp==[f"Wyjedź o {dt}, żeby być na {A.strftime('%H:%M')} – z pięciominutowym zapasem."] and await pg.evaluate("()=>$('arrBy').value")==A.strftime('%Y-%m-%dT%H:%M'),(ok,sp,dt))
        A2=(datetime.datetime.now()+datetime.timedelta(minutes=9)).replace(second=0,microsecond=0)
        sp=await say(pg,'przyjazd na '+A2.strftime('%-H %M'))   # dwukropek zamieniony na spację
        t('za mało czasu: „Nie zdążysz na HH:MM – wyjeżdżając teraz, dojedziesz około HH:MM.”',len(sp)==1 and re.fullmatch(r'Nie zdążysz na '+A2.strftime('%H:%M')+r' – wyjeżdżając teraz, dojedziesz około \d\d:\d\d\.',sp[0]) is not None,sp)
        N0=datetime.datetime.now();P=(N0-datetime.timedelta(hours=2)).replace(second=0,microsecond=0)
        if P.date()!=N0.date():P=(N0-datetime.timedelta(minutes=10)).replace(second=0,microsecond=0)   # tuż po północy „dwie godziny temu” to wczoraj – ta godzina dziś jest jeszcze przed nami (poprawka testu, 25.12)
        if P.date()!=N0.date():t('godzina, która już minęła – (00:00–00:10: pominięte, wczorajsza godzina)',True)
        else:
          sp=await say(pg,'muszę dojechać na '+P.strftime('%-H:%M'))
          arr=await pg.evaluate("()=>$('arrBy').value")
          m=re.match(r'Wyjedź (jutro )?o (\d\d):(\d\d)',sp[0]) if len(sp)==1 else None
          if m and not m.group(1):   # przyjazd jutro tuż po północy – wyjazd może wypaść jeszcze dziś przed północą („Wyjedź o 23:47…”; poprawka testu, 26.12)
              dep=N0.replace(hour=int(m.group(2)),minute=int(m.group(3)),second=0,microsecond=0);okm=dep>N0-datetime.timedelta(minutes=1) and (P+datetime.timedelta(days=1))-dep<datetime.timedelta(hours=3)
          else:okm=bool(m)
          t('godzina, która już minęła – jutro (od wersji 488 „Wyjedź jutro o …”; gdy wyjazd wypada dziś przed północą – „Wyjedź o …”)',arr==(P+datetime.timedelta(days=1)).strftime('%Y-%m-%dT%H:%M') and okm,(arr,sp))
        sp=await say(pg,'chcę być na 25:00',1500)
        t('niemożliwa godzina – prośba o powtórzenie',sp==['Nie rozumiem tej godziny. Powiedz na przykład: chcę być na 8:00.'],sp)
        await pg.evaluate("()=>{const e=$('arrBy');e.value='';e.dispatchEvent(new Event('change',{bubbles:true}))}");await pg.wait_for_timeout(300)
        await until(pg,"()=>!(planRoute.dt instanceof Date)&&$('rinfo').textContent.startsWith('Trasa:')",20000)
        await fix(pg,51.1079,17.0385,30,0);await pg.evaluate("()=>{try{voiceGo.stop()}catch(e){}$('go').click()}")
        await until(pg,"()=>!!route&&!window.planPend",10000)
        sp=await say(pg,'chcę być na 8:00',1500)
        t('w czasie jazdy – czy zdążymy (od wersji 482; dotąd „Jesteśmy już w drodze.”), planer zamknięty',len(sp)==1 and bool(re.match(r'^(Zdążymy – |Nie zdążymy – |Będzie na styk – |Jest już po )',sp[0])) and not await pg.evaluate("()=>!!window.planPend||$('arrBy').value!==''"),sp)
        t('pomoc głosowa – „Chcę być na 8:00”',await pg.evaluate("()=>VHELP.flat().includes('Chcę być na 8:00')"))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
