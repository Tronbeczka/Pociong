# Wersja 466: głos – „kiedy najlepiej wyjechać” (i podobne): bez celu, w jeździe, bez przejazdów, bez rozkładu, z możliwym pociągiem i przesunięciem
# wyjazdu, bez pociągów, z ustawioną godziną wyjazdu (także dalej niż 2 h); pomoc głosowa
import asyncio,sys,os,json,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v466.html');VER=os.environ.get('VER','wersja 466')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
STUB="""()=>{xStaticRoute=async P=>{const at=f=>P[Math.min(P.length-1,Math.floor(P.length*f))];window.__xy=window.__xy||[at(.3),at(.7)];
  return {elements:window.__none?[]:window.__xy.map((a,i)=>({type:'node',id:9600+i,lat:a[0],lon:a[1],tags:{railway:'level_crossing','crossing:barrier':'full'}})),full:true}}}"""
GT="""(off)=>{gtfs=[];window.__off=off;window.__T0=null;xDepartures=c=>{const R=route;if(!R||!R.pts||c.id!==9600)return [];const m=projRoute(R,c.lat,c.lon,0,R.pts.length-2);
    if(window.__T0==null)window.__T0=nowT()+Math.max(0,routeT(R,m.along)-routeT(R,R.along||0));return window.__off.map(o=>({t:window.__T0+o,late:0,name:'IC 6101 → Kraków Główny',live:false,along:null,sp:null}))}}"""
async def say(pg,txt,wait=400):
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>window.voiceCmd(x)",txt);await pg.wait_for_timeout(wait)
    return await pg.evaluate("()=>window.__sp.slice()")
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def plan(pg,cond):
    await pg.evaluate("()=>{if($('pick').style.display!=='none')$('pickx').click()}");await pg.wait_for_timeout(400)
    await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
    await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
    return await until(pg,cond)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        sp=await say(pg,'kiedy najlepiej wyjechać')
        t('bez celu – „Najpierw wybierz cel…”',sp==['Najpierw wybierz cel – wtedy powiem, kiedy najlepiej wyjechać.'],sp)
        await pg.evaluate(STUB)
        ok=await plan(pg,"()=>!!route&&Array.isArray(route.xs)&&route.xs.length===2&&$('rxinfo').textContent.length>0")
        sp=await say(pg,'o której wyjechać')
        t('bez rozkładu – „Rozkład jazdy jest niedostępny…”',ok and sp==['Rozkład jazdy jest niedostępny – nie wiem, kiedy pociągi przejadą przez przejazdy na trasie.'],(ok,sp))
        await pg.evaluate(GT,[30,210,330])
        ok=await plan(pg,"()=>!!$('rxDet')&&$('rxinfo').textContent.includes('omija je wg rozkładu')")
        sp=await say(pg,'kiedy najlepiej wyjechać')
        t('możliwy pociąg: „Według rozkładu możliwy pociąg przy jednym przejeździe. Wyjazd za około 8 minut je omija.”',ok and sp==['Według rozkładu możliwy pociąg przy jednym przejeździe. Wyjazd za około 8 minut je omija.'],(ok,sp))
        await pg.evaluate(GT,[1500])
        ok=await plan(pg,"()=>!!$('rxDet')&&$('rxinfo').textContent.includes('brak pociągów')")
        sp=await say(pg,'kiedy ruszamy')
        t('bez pociągów: „Według rozkładu teraz na przejazdach na trasie nie powinno być pociągów pasażerskich.”',ok and sp==['Według rozkładu teraz na przejazdach na trasie nie powinno być pociągów pasażerskich.'],(ok,sp))
        dep=(datetime.datetime.now()+datetime.timedelta(days=1)).replace(hour=8,minute=0,second=0,microsecond=0)
        await pg.evaluate("(v)=>{const e=$('dep');e.value=v;e.dispatchEvent(new Event('change',{bubbles:true}))}",dep.strftime('%Y-%m-%dT%H:%M'))
        ok=await until(pg,"()=>planRoute.dt instanceof Date&&!!$('rxDet')",20000);await pg.wait_for_timeout(800)
        sp=await say(pg,'kiedy najlepiej wyjechać')
        t('wyjazd jutro 8:00 – „Prognoza pociągów sięga tylko dwóch godzin naprzód…”',ok and sp==['Prognoza pociągów sięga tylko dwóch godzin naprzód – zapytaj bliżej wyjazdu.'],(ok,sp))
        d2=(datetime.datetime.now()+datetime.timedelta(minutes=40)).replace(second=0,microsecond=0)
        await pg.evaluate("(v)=>{const e=$('dep');e.value=v;e.dispatchEvent(new Event('change',{bubbles:true}))}",d2.strftime('%Y-%m-%dT%H:%M'))
        ok=await until(pg,f"()=>planRoute.dt instanceof Date&&planRoute.dt.getMinutes()==={d2.minute}&&!!$('rxDet')&&$('rxinfo').textContent.includes('brak pociągów')",20000)
        sp=await say(pg,'kiedy najlepiej wyjechać')
        t(f'wyjazd o {d2.strftime("%H:%M")} – „Przy wyjeździe o {d2.strftime("%H:%M")} na przejazdach nie powinno być pociągów pasażerskich.”',ok and sp==[f'Przy wyjeździe o {d2.strftime("%H:%M")} na przejazdach nie powinno być pociągów pasażerskich.'],(ok,sp))
        await pg.evaluate("()=>{const e=$('dep');e.value='';e.dispatchEvent(new Event('change',{bubbles:true}))}");await pg.wait_for_timeout(300)
        await pg.evaluate("()=>{if($('pick').style.display!=='none')$('pickx').click()}");await pg.wait_for_timeout(400)
        await pg.evaluate("()=>{F.from.pt={lat:51.1079,lon:17.0385,label:'Start'};F.from.el.value='Start';F.to.pt={lat:51.03,lon:16.77,label:'Cel'};F.to.el.value='Cel';$('pick').style.display='flex';$('go').click()}")
        ok=await until(pg,"()=>!!window.preview&&!!route&&Array.isArray(route.xs)&&route.xs.length===2&&!!route.fcHit",20000)
        sp=await say(pg,'kiedy najlepiej wyjechać')
        t('podgląd trasy z wybranego startu – prognoza jak w planerze (nie „Jesteśmy już w drodze.”)',ok and sp==['Według rozkładu teraz na przejazdach na trasie nie powinno być pociągów pasażerskich.'],(ok,sp))
        await pg.evaluate("()=>{$('closeNav').click();F.from.pt=null;F.from.el.value=''}");await pg.wait_for_timeout(600)
        await pg.evaluate("()=>{window.__none=true}")
        ok=await plan(pg,"()=>!!route&&Array.isArray(route.xs)&&route.xs.length===0&&$('rxinfo').textContent.length>0")
        sp=await say(pg,'kiedy najlepiej wyjechać')
        t('trasa bez przejazdów – „Na trasie nie ma przejazdów kolejowych – możesz jechać od razu.”',ok and sp==['Na trasie nie ma przejazdów kolejowych – możesz jechać od razu.'],(ok,sp))
        await fix(pg,51.1079,17.0385,30,0);await pg.evaluate("()=>{try{voiceGo.stop()}catch(e){}$('go').click()}");await pg.wait_for_timeout(1500)
        await until(pg,"()=>!!route&&!window.planPend",10000)
        sp=await say(pg,'kiedy najlepiej wyjechać')
        t('w czasie jazdy – „Jesteśmy już w drodze.”',sp==['Jesteśmy już w drodze.'],sp)
        vh=await pg.evaluate("()=>VHELP.flat().includes('Kiedy najlepiej wyjechać?')")
        t('pomoc głosowa – „Kiedy najlepiej wyjechać?”',vh)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
