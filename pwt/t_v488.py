# Wersja 488: „jutro” przy godzinach z planera (co najmniej 6 h od teraz): „Wyjedź jutro o …”, „Prognoza na jutro …”, dolny pasek, „ile do celu”;
# głos: „chcę być jutro na 9:00”, „jutro chcę być na …”, „przyjazd jutro na 9:15” (po północy do 4:00 „jutro” to ten ranek); dzisiejsze godziny bez dnia
import asyncio,sys,os,json,re,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v488.html');VER=os.environ.get('VER','wersja 488')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def say(pg,txt):
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt)
    await until(pg,"()=>window.__sp.length>0",20000);return await pg.evaluate("()=>window.__sp.slice()")
async def setf(pg,id,v):
    await pg.evaluate("([id,v])=>{const e=$(id);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))}",[id,v])
def dstr(d):return d.strftime('%Y-%m-%dT%H:%M')
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        now=datetime.datetime.now();tom=(now+datetime.timedelta(days=1)).date()
        def exp(d):   # jak dayPfx: dzień tylko ≥ 6 h od teraz
            n=datetime.datetime.now()
            if (d-n).total_seconds()<6*3600 or d.date()==n.date():return ''
            if d.date()==(n+datetime.timedelta(days=1)).date():return 'jutro '
            return f'{d.day}.{d.month:02d} '   # pl-PL: miesiąc dwucyfrowo („1.01”) – dotąd test zakładał „1.1” i zawodził w styczniu–wrześniu
        cases=[now+datetime.timedelta(hours=1),now+datetime.timedelta(hours=7),now+datetime.timedelta(hours=30),now+datetime.timedelta(days=3)]
        got=await pg.evaluate("(L)=>L.map(s=>{const d=new Date(s);return [dayPfx(d),dayPfx(d,1)]})",[c.strftime('%Y-%m-%dT%H:%M:%S') for c in cases])
        want=[exp(c) for c in cases]
        ok=all(g[0]==w for g,w in zip(got,want))
        months=['stycznia','lutego','marca','kwietnia','maja','czerwca','lipca','sierpnia','września','października','listopada','grudnia']
        ok2=all((g[1]==w if w in ('','jutro ') else g[1]==f'{c.day} {months[c.month-1]} ') for g,w,c in zip(got,want,cases))
        t('dayPfx: za 1 h – bez dnia; za 7 h – dziś bez dnia / „jutro”; dalej – „jutro” albo „D.M” (głosem „D miesiąca”)',ok and ok2,(got,want))
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!route&&!!window.planPend&&$('rinfo').textContent.includes('Trasa')",20000)
        a=datetime.datetime.combine(tom,datetime.time(8,0))
        await setf(pg,'arrBy',dstr(a))
        ok=ok and await until(pg,"()=>planRoute.dt instanceof Date&&/^Wyjedź /.test($('rinfo').textContent)",25000)
        await pg.evaluate("()=>$('pkMap').click()");await pg.wait_for_timeout(1200)   # dolny pasek – trasa na mapie (jak w t_v474)
        r=await pg.evaluate("()=>({ri:$('rinfo').textContent,eta:etaText(),bs:$('bsub').textContent})")
        await pg.evaluate("()=>$('pkMapBack').click()");await pg.wait_for_timeout(400)
        t('„Przyjazd na godzinę” jutro 8:00 – „Wyjedź jutro o 07:…, żeby być ok. 08:00”',ok and bool(re.match(r'^Wyjedź jutro o 07:\d\d, żeby być ok\. 08:00 \(5 min zapasu\)',r['ri'])),r)
        t('… „ile do celu”: „Przyjazd jutro o …”',bool(re.search(r'\. Przyjazd jutro o 0[78]:\d\d\.$',r['eta'] or '')),r)
        t('… dolny pasek: „przyjazd jutro …”',bool(re.search(r'przyjazd jutro 0[78]:\d\d',r['bs'])),r)
        await setf(pg,'arrBy','');await setf(pg,'dep',dstr(a))
        ok=await until(pg,"()=>planRoute.dt instanceof Date&&$('rinfo').textContent.startsWith('Prognoza na ')",25000)
        r=await pg.evaluate("()=>$('rinfo').textContent")
        t('wyjazd jutro 8:00 – „Prognoza na jutro 08:00 · Trasa…”',ok and r.startswith('Prognoza na jutro 08:00 · Trasa'),r)
        d1=now+datetime.timedelta(minutes=50)
        await setf(pg,'dep',dstr(d1))
        ok=await until(pg,f"()=>planRoute.dt instanceof Date&&planRoute.dt.getMinutes()==={d1.minute}&&$('rinfo').textContent.startsWith('Prognoza na ')",25000)
        await pg.evaluate("()=>$('pkMap').click()");await pg.wait_for_timeout(1200)
        r=await pg.evaluate("()=>({ri:$('rinfo').textContent,bs:$('bsub').textContent})")
        await pg.evaluate("()=>$('pkMapBack').click()");await pg.wait_for_timeout(400)
        t('wyjazd za 50 min – bez dnia („Prognoza na HH:MM”, „przyjazd HH:MM”)',ok and bool(re.match(r'^Prognoza na \d\d:\d\d · ',r['ri'])) and bool(re.search(r'przyjazd \d\d:\d\d',r['bs'])) and 'jutro' not in r['bs'],r)
        await setf(pg,'dep','')
        await until(pg,"()=>!(planRoute.dt instanceof Date)&&$('rinfo').textContent.startsWith('Trasa:')",20000)
        tmr=datetime.datetime.now().hour>=4   # po północy (do 4:00) „jutro” to ten ranek
        sp=await say(pg,'chcę być jutro na 9:00')
        av=await pg.evaluate("()=>$('arrBy').value")
        ed=(tom if tmr else datetime.date.today()).strftime('%Y-%m-%d')
        t('głos „chcę być jutro na 9:00” – przyjazd jutro 9:00 i „Wyjedź jutro o …”',av==ed+'T09:00' and bool(sp) and bool(re.match(r'^Wyjedź '+('jutro ' if tmr else '')+r'o 08:\d\d, żeby być na 09:00 – z pięciominutowym zapasem\.$',sp[0])),(sp,av,ed))
        x=datetime.datetime.now()+datetime.timedelta(minutes=90)
        sp=await say(pg,f'jutro chcę być na {x.hour}:{x.minute:02d}')
        av=await pg.evaluate("()=>$('arrBy').value")
        ed2=((x.date()+datetime.timedelta(days=1)) if (tmr and x.date()==datetime.date.today()) else x.date()).strftime('%Y-%m-%d')
        t('„jutro chcę być na …” (godzina jeszcze dziś) – jutro',av==f'{ed2}T{x.hour:02d}:{x.minute:02d}',(sp,av,ed2))
        sp=await say(pg,'przyjazd jutro na 9:15')
        av=await pg.evaluate("()=>$('arrBy').value")
        t('„przyjazd jutro na 9:15” – rozumiane (dotąd „Nie rozumiem”)',av==ed+'T09:15' and bool(sp) and sp[0].startswith('Wyjedź '),(sp,av))
        x=datetime.datetime.now()+datetime.timedelta(minutes=70)
        sp=await say(pg,f'chcę być na {x.hour}:{x.minute:02d}')
        t('dzisiejsza godzina (za 70 min) – „Wyjedź o …” bez dnia',bool(sp) and bool(re.match(r'^Wyjedź (o \d\d:\d\d|teraz)',sp[0])) and 'jutro' not in sp[0],sp)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
