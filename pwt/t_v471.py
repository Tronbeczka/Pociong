# Wersja 471: „Przyjazd na godzinę” – wyjazd = przyjazd − czas jazdy − 5 min („Wyjedź o …, żeby być ok. … (5 min zapasu)”), prognoza i lista
# przejazdów od tej godziny; za późno – „Nie zdążysz na …”; tuż-tuż – „Wyjedź teraz…”; minione – bez znaczenia; wyjazd i przyjazd wykluczają się
import asyncio,sys,os,json,re,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v471.html');VER=os.environ.get('VER','wersja 471')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
STUB="""()=>{xStaticRoute=async P=>{const at=f=>P[Math.min(P.length-1,Math.floor(P.length*f))];window.__xy=window.__xy||[at(.3),at(.7)];
  return {elements:window.__xy.map((a,i)=>({type:'node',id:9600+i,lat:a[0],lon:a[1],tags:{railway:'level_crossing','crossing:barrier':'full'}})),full:true}}}"""
SETA="(v)=>{const e=$('arrBy');e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))}"
SETD="(v)=>{const e=$('dep');e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))}"
ST="()=>({ri:$('rinfo').textContent,dt:planRoute.dt instanceof Date?planRoute.dt.getTime():null,dur:planRoute.r?planRoute.r.duration:null,dep:$('dep').value,arr:$('arrBy').value,sum:$('more').querySelector('summary small').textContent,x0:($('rxList').querySelector('.xt')||{}).textContent})"
def hm(ms):return datetime.datetime.fromtimestamp(ms/1000).strftime('%H:%M')
def loc(d):return d.strftime('%Y-%m-%dT%H:%M')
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
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate(STUB)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!route&&!!$('rxDet')&&$('rinfo').textContent.indexOf('Trasa:')>=0")
        s0=await pg.evaluate(ST);D=s0['dur']
        t('pole „Przyjazd na godzinę” w „Więcej opcji” (z ikoną i opisem)',ok and await pg.evaluate("()=>!!$('arrBy')&&!!$('arrBy').closest('.fld').querySelector('svg.ic')&&$('arrBy').closest('#more')!==null"),s0)
        A=(datetime.datetime.now()+datetime.timedelta(minutes=60)).replace(second=0,microsecond=0)
        await pg.evaluate(SETA,loc(A))
        ok=await until(pg,"()=>planRoute.dt instanceof Date&&$('rinfo').textContent.startsWith('Wyjedź o ')&&!!$('rxDet')",20000)
        s=await pg.evaluate(ST)
        exp=(int(A.timestamp()*1000)-int((s['dur']+300)*1000))//60000*60000
        t('przyjazd za godzinę: „Wyjedź o HH:MM, żeby być ok. HH:MM (5 min zapasu) · Trasa: …”, wyjazd dla prognozy ustawiony',ok and s['dt']==exp and s['ri'].startswith(f"Wyjedź o {hm(exp)}, żeby być ok. {A.strftime('%H:%M')} (5 min zapasu) · Trasa: "),(ok,s,hm(exp)))
        jt='jutro ' if A.date()!=datetime.datetime.now().date() else ''   # po północy – „jutro”
        t('… „Więcej opcji”: „przyjazd HH:MM”; pole wyjazdu puste',s['sum']==f"przyjazd {jt}{A.strftime('%H:%M')}" and s['dep']=='',s)
        mx=lambda h:int(h[:2])*60+int(h[3:])
        t('… lista przejazdów z godzinami od tego wyjazdu',bool(s['x0']) and 0<=(mx(s['x0'])-mx(hm(exp)))%1440<=25,s)
        A2=(datetime.datetime.now()+datetime.timedelta(minutes=8)).replace(second=0,microsecond=0)
        await pg.evaluate(SETA,loc(A2))
        ok=await until(pg,"()=>$('rinfo').textContent.startsWith('Nie zdążysz')",20000)
        s=await pg.evaluate(ST)
        t('za mało czasu: „Nie zdążysz na HH:MM – wyjeżdżając teraz, dojedziesz ok. HH:MM · …”, wyjazd „teraz”',ok and s['dt'] is None and re.match(r'Nie zdążysz na '+A2.strftime('%H:%M')+r' – wyjeżdżając teraz, dojedziesz ok\. \d\d:\d\d · Trasa: ',s['ri']) is not None,(ok,s))
        A3=(datetime.datetime.now()+datetime.timedelta(seconds=D+6*60)).replace(second=0,microsecond=0)
        await pg.evaluate(SETA,loc(A3))
        ok=await until(pg,"()=>$('rinfo').textContent.startsWith('Wyjedź teraz')",20000)
        s=await pg.evaluate(ST)
        t('wyjazd wypadłby za mniej niż 5 min: „Wyjedź teraz, żeby być ok. HH:MM · …”',ok and s['dt'] is None and s['ri'].startswith(f"Wyjedź teraz, żeby być ok. {A3.strftime('%H:%M')} · Trasa: "),(ok,s))
        Dp=(datetime.datetime.now()+datetime.timedelta(minutes=40)).replace(second=0,microsecond=0)
        await pg.evaluate(SETD,loc(Dp))
        ok=await until(pg,"()=>planRoute.dt instanceof Date&&$('rinfo').textContent.startsWith('Prognoza na ')",20000)
        s=await pg.evaluate(ST)
        t('wpisanie godziny wyjazdu czyści przyjazd (wyjazd albo przyjazd)',ok and s['arr']=='' and s['dep']==loc(Dp),(ok,s))
        await pg.evaluate(SETA,loc(A))
        ok=await until(pg,"()=>$('rinfo').textContent.startsWith('Wyjedź o ')",20000)
        s=await pg.evaluate(ST)
        t('… i odwrotnie: przyjazd czyści godzinę wyjazdu',ok and s['dep']=='' and s['arr']==loc(A),(ok,s))
        P=(datetime.datetime.now()-datetime.timedelta(minutes=30)).replace(second=0,microsecond=0)
        await pg.evaluate(SETA,loc(P))
        ok=await until(pg,"()=>$('rinfo').textContent.startsWith('Trasa: ')&&!(planRoute.dt instanceof Date)",20000)
        s=await pg.evaluate(ST)
        t('godzina przyjazdu, która minęła – bez znaczenia (zwykła trasa „teraz”)',ok and s['sum']=='godzina wyjazdu, unikanie dróg, paliwo',(ok,s))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
