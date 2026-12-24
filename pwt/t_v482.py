# Wersja 482: głos w czasie jazdy – „chcę być na HH:MM”: zdążymy (z zapasem), na styk, nie zdążymy (spóźnienie), już po czasie;
# duże różnice w godzinach i minutach; przyjazd ten sam co w „ile do celu”
import asyncio,sys,os,json,re
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v482.html');VER=os.environ.get('VER','wersja 482')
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
NOW="(m)=>{const d=new Date(Date.now()+m*60000);return [d.getHours(),d.getMinutes()]}"
def mins(h):a,b=h.split(':');return int(a)*60+int(b)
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
        h,m=await pg.evaluate(TG,10)
        sp=await say(pg,f'chcę być na {h}:{m:02d}')
        mt=re.match(r'^Zdążymy – na miejscu będziemy około (\d\d:\d\d), (9|10|11) minut przed czasem\.$',sp[0] if sp else '')
        t(f'„chcę być na {h}:{m:02d}” (10 min po przyjeździe) – „Zdążymy – na miejscu będziemy około …, 10 minut przed czasem.”',bool(mt),sp)
        et=await pg.evaluate("()=>etaText()")
        me=re.search(r'Przyjazd o (\d\d:\d\d)',et or '')
        t('… przyjazd ten sam co w „ile do celu”',bool(mt) and bool(me) and abs((mins(mt.group(1))-mins(me.group(1))+720)%1440-720)<=1,(sp,et))
        h,m=await pg.evaluate(TG,-10)
        sp=await say(pg,f'muszę dojechać na {h} {m:02d}')
        t('10 min przed przyjazdem – „Nie zdążymy – …, 10 minut po czasie.”',bool(sp) and bool(re.match(r'^Nie zdążymy – na miejscu będziemy około \d\d:\d\d, (9|10|11) minut po czasie\.$',sp[0])),sp)
        h,m=await pg.evaluate(TG,0)
        sp=await say(pg,f'chcę być na {h}:{m:02d}')
        t('godzina przyjazdu – „Będzie na styk – na miejscu będziemy około ….”',bool(sp) and bool(re.match(r'^Będzie na styk – na miejscu będziemy około \d\d:\d\d\.$',sp[0])),sp)
        h,m=await pg.evaluate(TG,75)
        sp=await say(pg,f'chcę być na {h}:{m:02d}')
        t('75 min po przyjeździe – „…, godzinę i 15 minut przed czasem.”',bool(sp) and bool(re.match(r'^Zdążymy – na miejscu będziemy około \d\d:\d\d, godzinę i 1[456] minut przed czasem\.$',sp[0])),sp)
        h,m=await pg.evaluate(TG,121)
        sp=await say(pg,f'przyjazd na {h}:{m:02d}')
        t('ok. 2 h po przyjeździe – „…, 2 godziny i minutę przed czasem.” (albo bez minut)',bool(sp) and bool(re.match(r'^Zdążymy – na miejscu będziemy około \d\d:\d\d, 2 godziny( i (minutę|2 minuty))? przed czasem\.$',sp[0])),sp)
        h,m=await pg.evaluate(NOW,-30)
        sp=await say(pg,f'chcę być na {h}:{m:02d}')
        t(f'godzina sprzed pół godziny – „Jest już po {h:02d}:{m:02d}. Na miejscu będziemy około ….”',sp==[f'Jest już po {h:02d}:{m:02d}. Na miejscu będziemy około '+sp[0][-6:-1]+'.'] if sp else False,sp)
        mode=await pg.evaluate("()=>({arr:$('arrBy').value,pend:!!window.planPend,pick:$('pick').style.display})")
        t('w czasie jazdy nic nie zmienia w planerze (bez „Przyjazd na godzinę”, planer zamknięty)',mode['arr']=='' and not mode['pend'] and mode['pick']=='none',mode)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
