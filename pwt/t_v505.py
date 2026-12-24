# Wersja 505: dolny pasek w jeździe z godziną celu – godzina przyjazdu zielona (zdążymy, także na styk) albo czerwona (spóźnienie);
# kontrast ≥ 4,5 w dzień i w nocy; tekst paska bez zmian; bez godziny celu i w planerze – bez koloru
import asyncio,sys,os,json,re,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v505.html');VER=os.environ.get('VER','wersja 505')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
GOAL="(m)=>{const e=Math.round((Date.now()+routeRem(route)*1000)/60000)*60000;window.arrGoal=m==null?null:{t:e+m*60000,lat:endPt.lat,lon:endPt.lon,w:0};barTrip()}"
BAR="""()=>{const s=$('bsub'),e=s.querySelector('.eg');
  const P=x=>x.match(/[\\d.]+/g).map(Number),L=c=>{const f=v=>{v/=255;return v<=.03928?v/12.92:Math.pow((v+.055)/1.055,2.4)};return .2126*f(c[0])+.7152*f(c[1])+.0722*f(c[2])};
  let cr=null;if(e){let b=$('bar'),bg=null;while(b){const c=P(getComputedStyle(b).backgroundColor);if(c.length<4||c[3]>0.99){bg=c;break}b=b.parentElement}
    const a=L(P(getComputedStyle(e).color)),z=L(bg||[255,255,255]);cr=Math.round((Math.max(a,z)+.05)/(Math.min(a,z)+.05)*100)/100}
  return {t:s.textContent,k:e?e.className:null,et:e?e.textContent:null,cr}}"""
async def main():
    t=T()
    async with async_playwright() as p:
        for night in (False,True):
            N='noc: ' if night else ''
            b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,night=night,ls={'wxMap':'false','xhint':'true','hint104':'1'})
            if not night:t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
            await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
            await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
            await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
            ok=await until(pg,"()=>!!route&&!!window.planPend&&$('rinfo').textContent.includes('Trasa')",20000)
            await fix(pg,51.1079,17.0385,30,0);await pg.evaluate("()=>{try{voiceGo.stop()}catch(e){}$('go').click()}");await pg.wait_for_timeout(1500)
            ok=ok and await until(pg,"()=>!!route&&!window.planPend&&!window.planMap&&!window.preview",10000)
            await pg.evaluate(GOAL,None);r=await pg.evaluate(BAR)
            t(N+'bez godziny celu – bez koloru',ok and r['k'] is None and bool(re.search(r'przyjazd \d\d:\d\d',r['t'])),r)
            await pg.evaluate(GOAL,10);r=await pg.evaluate(BAR)
            t(N+'zdążymy (10 min zapasu) – godzina zielona, kontrast ≥ 4,5, tekst bez zmian',r['k']=='eg ok' and bool(re.fullmatch(r'\d\d:\d\d',r['et'] or '')) and (r['cr'] or 0)>=4.5 and bool(re.search(r'· przyjazd \d\d:\d\d',r['t'])),r)
            await pg.evaluate("()=>{$('bsub').scrollIntoView()}");await pg.screenshot(path=f"/tmp/pwt/out/v505_{'n' if night else 'd'}_ok.png")
            await pg.evaluate(GOAL,-1);r=await pg.evaluate(BAR)
            t(N+'na styk (minuta po) – zielona',r['k']=='eg ok',r)
            await pg.evaluate(GOAL,-6);r=await pg.evaluate(BAR)
            t(N+'spóźnienie 6 min – czerwona, kontrast ≥ 4,5',r['k']=='eg late' and (r['cr'] or 0)>=4.5,r)
            await pg.screenshot(path=f"/tmp/pwt/out/v505_{'n' if night else 'd'}_late.png")
            if not night:
                await pg.evaluate("(m)=>{window.arrGoal={t:Date.now()+3600e3,lat:endPt.lat+0.1,lon:endPt.lon,w:0};barTrip()}",0);r=await pg.evaluate(BAR)
                t('godzina dla innego celu – bez koloru',r['k'] is None,r)
                await pg.evaluate("()=>{window.arrGoal=null;const d=new Date(Date.now()+3*3600e3),p=x=>String(x).padStart(2,'0');$('arrBy').value=d.getFullYear()+'-'+p(d.getMonth()+1)+'-'+p(d.getDate())+'T'+p(d.getHours())+':'+p(d.getMinutes());barTrip()}");r=await pg.evaluate(BAR)
                t('godzina z „Przyjazd na godzinę” (zanim sprawdzi ją ostrzeganie) – zielona',r['k']=='eg ok',r)
            err=[l for l in logs if 'pageerror' in l]
            t(N+'bez błędów strony',not err,err[:3])
            await b.close()
    t.end()
asyncio.run(main())
