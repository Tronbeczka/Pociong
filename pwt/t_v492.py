# Wersja 492: godzina wyjazdu głosem – „wyjazd o …”, „wyjeżdżam jutro o 7”, „wyjazd za 20 minut / pół godziny”, „wyjazd teraz”,
# „usuń godzinę wyjazdu”, „bez godziny przyjazdu”; godzina za mniej niż 5 min – jak teraz; bez celu i w jeździe – osobne odpowiedzi; pomoc
import asyncio,sys,os,json,re,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v492.html');VER=os.environ.get('VER','wersja 492')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def say(pg,txt):
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt)
    await until(pg,"()=>window.__sp.length>0",20000);await pg.wait_for_timeout(200);return await pg.evaluate("()=>window.__sp.slice()")
ST="()=>({dep:$('dep').value,arr:$('arrBy').value,dt:planRoute.dt instanceof Date?planRoute.dt.toTimeString().slice(0,5):null,eta:planRoute.dt instanceof Date?new Date(planRoute.dt.getTime()+routeRem(route)*1000).toTimeString().slice(0,5):new Date(Date.now()+routeRem(route)*1000).toTimeString().slice(0,5)})"
def mins(h):a,b=h.split(':');return int(a)*60+int(b)
def near(a,b,tol=1):return abs((mins(a)-mins(b)+720)%1440-720)<=tol
def dstr(d):return d.strftime('%Y-%m-%dT%H:%M')
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        sp=await say(pg,'wyjazd o 7:30')
        t('bez celu – „Najpierw powiedz, dokąd jedziemy – wtedy ustawię godzinę wyjazdu.”',sp==['Najpierw powiedz, dokąd jedziemy – wtedy ustawię godzinę wyjazdu.'],sp)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!route&&!!window.planPend&&$('rinfo').textContent.includes('Trasa')",20000)
        a=(datetime.datetime.now()+datetime.timedelta(minutes=75)).replace(second=0,microsecond=0)
        await pg.evaluate("(v)=>{const e=$('arrBy');e.value=v;e.dispatchEvent(new Event('change',{bubbles:true}))}",dstr(a))
        await until(pg,"()=>/^Wyjedź /.test($('rinfo').textContent)",20000)
        d=(datetime.datetime.now()+datetime.timedelta(minutes=40)).replace(second=0,microsecond=0)
        sp=await say(pg,f'wyjazd o {d.hour}:{d.minute:02d}')
        r=await pg.evaluate(ST)
        m=re.match(r'^Wyjazd o (\d\d:\d\d) – na miejscu około (\d\d:\d\d)\.$',sp[0] if sp else '')
        t('„wyjazd o H:MM” – godzina wyjazdu ustawiona, „Przyjazd na godzinę” wyczyszczony, „Wyjazd o … – na miejscu około …”',ok and bool(m) and r['dep']==dstr(d) and r['arr']=='' and m.group(1)==d.strftime('%H:%M') and near(m.group(2),r['eta']),(sp,r))
        tmr=datetime.datetime.now().hour>=4
        sp=await say(pg,'wyjeżdżam jutro o 7')
        r=await pg.evaluate(ST)
        dd=(datetime.date.today()+datetime.timedelta(days=1 if tmr else 0)).strftime('%Y-%m-%d')
        t('„wyjeżdżam jutro o 7” – jutro 07:00, „Wyjazd jutro o 07:00 – …”',r['dep']==dd+'T07:00' and bool(sp) and sp[0].startswith('Wyjazd '+('jutro ' if tmr else '')+'o 07:00 – na miejscu około '),(sp,r))
        sp=await say(pg,'wyjazd za 20 minut')
        r=await pg.evaluate(ST);e=(datetime.datetime.now()+datetime.timedelta(minutes=20)).strftime('%H:%M')
        t('„wyjazd za 20 minut” – wyjazd za 20 min',bool(sp) and sp[0].startswith('Wyjazd o ') and r['dt'] is not None and near(r['dt'],e),(sp,r,e))
        sp=await say(pg,'wyjazd za pół godziny')
        r=await pg.evaluate(ST);e=(datetime.datetime.now()+datetime.timedelta(minutes=30)).strftime('%H:%M')
        t('„wyjazd za pół godziny” – wyjazd za 30 min',bool(sp) and r['dt'] is not None and near(r['dt'],e),(sp,r,e))
        sp=await say(pg,'usuń godzinę wyjazdu')
        r=await pg.evaluate(ST)
        t('„usuń godzinę wyjazdu” – bez godziny, „Wyjazd teraz – na miejscu około …”',r['dep']=='' and r['dt'] is None and bool(sp) and bool(re.match(r'^Wyjazd teraz – na miejscu około \d\d:\d\d\.$',sp[0])),(sp,r))
        await pg.evaluate("(v)=>{const e=$('arrBy');e.value=v;e.dispatchEvent(new Event('change',{bubbles:true}))}",dstr(a))
        await until(pg,"()=>/^Wyjedź /.test($('rinfo').textContent)",20000)
        sp=await say(pg,'bez godziny przyjazdu')
        r=await pg.evaluate(ST)
        t('„bez godziny przyjazdu” – „Przyjazd na godzinę” wyczyszczony, „Bez godziny przyjazdu – wyjazd teraz, na miejscu około …”',r['arr']=='' and r['dt'] is None and bool(sp) and bool(re.match(r'^Bez godziny przyjazdu – wyjazd teraz, na miejscu około \d\d:\d\d\.$',sp[0])),(sp,r))
        await say(pg,f'wyjazd o {d.hour}:{d.minute:02d}')
        sp=await say(pg,'wyjazd teraz')
        r=await pg.evaluate(ST)
        t('„wyjazd teraz” – bez godziny wyjazdu',r['dep']=='' and r['dt'] is None and bool(sp) and sp[0].startswith('Wyjazd teraz – na miejscu około '),(sp,r))
        n3=datetime.datetime.now()+datetime.timedelta(minutes=3)
        sp=await say(pg,f'wyjazd o {n3.hour}:{n3.minute:02d}')
        r=await pg.evaluate(ST)
        t('godzina za ok. 3 min – jak teraz („Wyjazd teraz – …”)',r['dep']=='' and r['dt'] is None and bool(sp) and sp[0].startswith('Wyjazd teraz – '),(sp,r))
        sp=await say(pg,'wyjazd o 25:10')
        t('niemożliwa godzina – prośba o powtórzenie',sp==['Nie rozumiem tej godziny. Powiedz na przykład: wyjazd o 7:30.'],sp)
        t('pomoc głosowa – „Wyjazd o 7:30”',await pg.evaluate("()=>VHELP.flat().includes('Wyjazd o 7:30')"))   # od 514 w grupie „Godzina wyjazdu i przyjazdu"
        await fix(pg,51.1079,17.0385,30,0);await pg.evaluate("()=>{try{voiceGo.stop()}catch(e){}$('go').click()}");await pg.wait_for_timeout(1500)
        await until(pg,"()=>!!route&&!window.planPend&&!window.planMap&&!window.preview",10000)
        sp=await say(pg,'wyjazd o 7:30')
        t('w czasie jazdy – „Jesteśmy już w drodze.”',sp==['Jesteśmy już w drodze.'],sp)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
