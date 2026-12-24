# Wersja 503: godzina przyjazdu na kartach tras, w „Nie zdążysz … dojedziesz ok. …” – zaokrąglona do minuty jak dolny pasek
# (czas przesunięty tak, że przyjazd wypada 45 s po pełnej minucie: dotąd karta pokazywała minutę wcześniej)
import asyncio,sys,os,json,re,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v503.html');VER=os.environ.get('VER','wersja 503')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
# Date.now przesunięte: teraz + czas trasy = pełna minuta + 45 s
SHIFT="""()=>{if(!window.__dn0)window.__dn0=Date.now.bind(Date);const r=window.__dn0,dur=planRoute.r.duration*1000,b=r()+dur,t=Math.floor(b/60000)*60000+45000;window.__sh=t-b;Date.now=()=>r()+window.__sh}"""
EXP="(ms)=>new Date(Math.round((Date.now()+ms)/60000)*60000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'})"
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!route&&!!window.planPend&&$('rinfo').textContent.includes('Trasa')&&!!document.querySelector('#altlist .arr')",20000)
        await pg.evaluate(SHIFT)
        await pg.evaluate("()=>renderAlts()");await pg.wait_for_timeout(200)
        r=await pg.evaluate("()=>{const a=[...document.querySelectorAll('#altlist .arr[data-dur]')].map(e=>({t:e.textContent,d:+e.dataset.dur}));return a}")
        exp=[await pg.evaluate(EXP,x['d']*1000) for x in r]
        t('karty tras – „przyjazd HH:MM” zaokrąglony do minuty (przyjazd 45 s po pełnej minucie)',ok and len(r)>0 and [x['t'] for x in r]==['przyjazd '+e for e in exp],(r,exp))
        await pg.evaluate("()=>$('pkMap').click()");await pg.wait_for_timeout(1200)
        bs=await pg.evaluate("()=>{barTrip();return $('bsub').textContent}")
        sel=await pg.evaluate("()=>{const e=document.querySelector('#altlist .alt.sel .arr, #altlist .sel .arr')||document.querySelector('#altlist .arr');return e?e.textContent:null}")
        m=re.search(r'przyjazd (\d\d:\d\d)',bs)
        t('… dolny pasek (trasa na mapie) – ta sama minuta co karta wybranej trasy',bool(m) and sel=='przyjazd '+m.group(1),(bs,sel))
        await pg.evaluate("()=>$('pkMapBack').click()");await pg.wait_for_timeout(400)
        a=(datetime.datetime.now()+datetime.timedelta(minutes=8)).replace(second=0,microsecond=0)
        await pg.evaluate("(v)=>{const e=$('arrBy');e.value=v;e.dispatchEvent(new Event('change',{bubbles:true}))}",a.strftime('%Y-%m-%dT%H:%M'))
        ok=await until(pg,"()=>$('rinfo').textContent.startsWith('Nie zdążysz')",20000)
        r=await pg.evaluate("()=>{const m=$('rinfo').textContent.match(/dojedziesz ok\\. (\\d\\d:\\d\\d)/);return {m:m&&m[1],ri:$('rinfo').textContent.slice(0,90)}}")
        e=await pg.evaluate(EXP,int(await pg.evaluate("()=>planRoute.r.duration*1000")))
        t('„Nie zdążysz … dojedziesz ok. HH:MM” – zaokrąglona do minuty',ok and r['m']==e,(r,e))
        await pg.evaluate("()=>{Date.now=window.__dn0}")
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
