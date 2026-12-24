# Wersja 475: tablica przejazdu tuż przed północą – „Będziesz tu ok. 00:05” bez „jutro” (do chwili mniej niż 6 h); wyjazd jutro rano – „jutro ok. …”
import asyncio,sys,os,json,re,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v475.html');VER=os.environ.get('VER','wersja 475')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
STUB="""()=>{xStaticRoute=async P=>{const at=f=>P[Math.min(P.length-1,Math.floor(P.length*f))];
  return {elements:[.2,.6].map((f,i)=>{const a=at(f);return {type:'node',id:9800+i,lat:a[0],lon:a[1],tags:{railway:'level_crossing','crossing:barrier':'full'}}}),full:true}}}"""
# zegar strony przesunięty na 23:56 dziś (Date i Date.now) – reszta działa jak zwykle
SHIFT="""(target)=>{const D0=Date,off=target-D0.now();window.Date=class extends D0{constructor(...a){if(!a.length)super(D0.now()+off);else super(...a)}static now(){return D0.now()+off}}}"""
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
        tg=datetime.datetime.now().replace(hour=23,minute=56,second=0,microsecond=0)
        await pg.evaluate(SHIFT,int(tg.timestamp()*1000))
        await fix(pg,51.1079,17.0385,30,0)
        await pg.evaluate(STUB)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!$('rxDet')&&$('rxList').querySelectorAll('.rxr').length===2")
        await pg.evaluate("()=>{$('rxDet').open=true}");await pg.wait_for_timeout(200)
        r=await pg.evaluate("()=>[...$('rxList').querySelectorAll('.xt')].map(e=>e.textContent)")
        await pg.click('#rxList .rxr >> nth=1');await pg.wait_for_timeout(500)
        ln=await pg.evaluate("()=>{const l=$('xBoard').querySelector('.xme');return l?l.textContent:null}")
        t('zegar 23:56, przejazd po północy: „Będziesz tu ok. 00:… (według trasy)” – bez „jutro”',ok and len(r)==2 and r[1].startswith('00:') and ln==f"Będziesz tu ok. {r[1]} (według trasy)",(ok,r,ln))
        await pg.evaluate("()=>{const x=$('xBoardX');if(x)x.click()}")
        dep=(tg+datetime.timedelta(days=1)).replace(hour=8,minute=0)
        await pg.evaluate("(v)=>{const e=$('dep');e.value=v;e.dispatchEvent(new Event('change',{bubbles:true}))}",dep.strftime('%Y-%m-%dT%H:%M'))
        ok=await until(pg,"()=>planRoute.dt instanceof Date&&!!$('rxDet')&&$('rxList').querySelectorAll('.rxr').length===2&&$('rxList').querySelector('.xt').textContent.startsWith('08:')",20000)
        await pg.wait_for_timeout(400)
        if not await pg.evaluate("()=>$('rxDet').open"):await pg.click('#rxDet summary');await pg.wait_for_timeout(300)
        x0=await pg.evaluate("()=>$('rxList').querySelector('.xt').textContent")
        await pg.click('#rxList .rxr >> nth=0');await pg.wait_for_timeout(500)
        ln=await pg.evaluate("()=>{const l=$('xBoard').querySelector('.xme');return l?l.textContent:null}")
        t('wyjazd jutro o 8:00 – „Będziesz tu jutro ok. 08:…”',ok and ln==f"Będziesz tu jutro ok. {x0} (według trasy)",(ok,x0,ln))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
