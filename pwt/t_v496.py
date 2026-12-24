# Wersja 496: „kiedy najlepiej wyjechać” przy „Przyjazd na godzinę” – najpierw godzina wyjazdu z planera („Wyjedź o …, żeby być na ….”,
# „Wyjedź teraz…”, „Nie zdążysz…”), potem prognoza „wtedy”; bez „możesz jechać od razu” i bez „Wyjazd za około X minut je omija”
import asyncio,sys,os,json,re,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v496.html');VER=os.environ.get('VER','wersja 496')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
STUB="""()=>{xStaticRoute=async P=>{const at=f=>P[Math.min(P.length-1,Math.floor(P.length*f))];window.__xy=window.__xy||[at(.3),at(.7)];
  return {elements:window.__none?[]:window.__xy.map((a,i)=>({type:'node',id:9600+i,lat:a[0],lon:a[1],tags:{railway:'level_crossing','crossing:barrier':'full'}})),full:true}};
  gtfs=[];window.__T=null;window.__o=[];xDepartures=(c,n)=>{if(c.id!==9600||window.__T==null)return [];
    return window.__o.map(x=>({t:window.__T+x,late:0,name:'IC 6101 → Kraków Główny',live:false,along:null,sp:null})).slice(0,n||8)}}"""
ARM="""(o)=>{window.__o=o;const R=route,c=R.xs.find(x=>x.id===9600),m=projRoute(R,c.lat,c.lon,0,R.pts.length-2);
  window.__T=(planRoute.dt instanceof Date?planRoute.dt.getTime()/1000:nowT()-routeT(R,R.along||0))+routeT(R,m.along);$('rxinfo').textContent='';route.fcRun()}"""
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def say(pg,txt):
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>{window.voiceCmd(x)}",txt);await pg.wait_for_timeout(500)
    return await pg.evaluate("()=>window.__sp.slice()")
SET="([id,v])=>{const e=$(id);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))}"
HM="(ms)=>new Date(ms).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'})"
def dstr(d):return d.strftime('%Y-%m-%dT%H:%M')
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate(STUB)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!route&&!!window.planPend&&$('rinfo').textContent.includes('Trasa')&&!!route.fcHit",20000)
        a=(datetime.datetime.now()+datetime.timedelta(minutes=75)).replace(second=0,microsecond=0);ah=a.strftime('%H:%M')
        await pg.evaluate(SET,['arrBy',dstr(a)])
        ok=ok and await until(pg,"()=>planRoute.dt instanceof Date&&$('rinfo').textContent.startsWith('Wyjedź o ')&&!!route.fcHit",20000)
        dh=await pg.evaluate("()=>planRoute.dt.toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'})")
        sp=await say(pg,'kiedy najlepiej wyjechać')
        t('„Przyjazd na godzinę”, bez pociągów – „Wyjedź o …, żeby być na …. Według rozkładu wtedy na przejazdach nie powinno być pociągów pasażerskich.”',ok and sp==[f'Wyjedź o {dh}, żeby być na {ah}. Według rozkładu wtedy na przejazdach nie powinno być pociągów pasażerskich.'],(ok,sp,dh,ah))
        await pg.evaluate(ARM,[20]);await until(pg,"()=>/omija/.test($('rxinfo').textContent)",8000)
        sh=await pg.evaluate("()=>route.fcShiftAt?new Date(route.fcShiftAt*1000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'}):null")
        sp=await say(pg,'o której wyjechać')
        t('… z pociągiem – „… Według rozkładu wtedy możliwy pociąg przy jednym przejeździe. Wyjazd o … je omija.”',sp==[f'Wyjedź o {dh}, żeby być na {ah}. Według rozkładu wtedy możliwy pociąg przy jednym przejeździe. Wyjazd o {sh} je omija.'],(sp,sh))
        # wyjazd teraz (przyjazd tuż po czasie jazdy + 8 min) i pociąg, który „wyjazd za 8 min” omija – bez tej rady (spóźnienie)
        await pg.evaluate("()=>{window.__T=null;window.__o=[]}")
        arr2=await pg.evaluate("()=>Date.now()+routeRem(route)*1000+8*60000")
        a2=datetime.datetime.fromtimestamp(arr2/1000).replace(second=0,microsecond=0);a2h=a2.strftime('%H:%M')
        await pg.evaluate(SET,['arrBy',dstr(a2)])
        ok=await until(pg,"()=>!(planRoute.dt instanceof Date)&&$('rinfo').textContent.startsWith('Wyjedź teraz')&&!!route.fcHit",20000)
        await pg.evaluate(ARM,[30,210,330]);await until(pg,"()=>/omija/.test($('rxinfo').textContent)",8000)
        sp=await say(pg,'kiedy najlepiej wyjechać')
        t('„Wyjedź teraz” – „Wyjedź teraz, żeby być na …. Według rozkładu możliwy pociąg …” bez „Wyjazd za około … minut je omija.”',ok and len(sp)==1 and sp[0].startswith(f'Wyjedź teraz, żeby być na {a2h}. Według rozkładu możliwy pociąg przy jednym przejeździe.') and 'je omija' not in sp[0],(ok,sp))
        # nie zdążysz
        a3=(datetime.datetime.now()+datetime.timedelta(minutes=8)).replace(second=0,microsecond=0)
        await pg.evaluate(SET,['arrBy',dstr(a3)])
        ok=await until(pg,"()=>$('rinfo').textContent.startsWith('Nie zdążysz')&&!!route.fcHit",20000)
        sp=await say(pg,'kiedy najlepiej wyjechać')
        t('„Nie zdążysz” – „Nie zdążysz na … – wyjeżdżając teraz, dojedziesz około …. Według rozkładu …”',ok and len(sp)==1 and bool(re.match(r'^Nie zdążysz na '+a3.strftime('%H:%M')+r' – wyjeżdżając teraz, dojedziesz około \d\d:\d\d\. Według rozkładu ',sp[0])),(ok,sp))
        # trasa bez przejazdów – bez „możesz jechać od razu”
        await pg.evaluate("()=>{window.__none=true}")
        await pg.evaluate(SET,['arrBy',dstr(a)])
        await pg.evaluate("()=>{if($('pick').style.display!=='none')$('pickx').click()}");await pg.wait_for_timeout(400)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!route&&Array.isArray(route.xs)&&route.xs.length===0&&planRoute.dt instanceof Date&&$('rinfo').textContent.startsWith('Wyjedź o ')",25000)
        dh=await pg.evaluate("()=>planRoute.dt.toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'})")
        sp=await say(pg,'kiedy najlepiej wyjechać')
        t('bez przejazdów – „Wyjedź o …, żeby być na …. Na trasie nie ma przejazdów kolejowych.”',ok and sp==[f'Wyjedź o {dh}, żeby być na {ah}. Na trasie nie ma przejazdów kolejowych.'],(ok,sp))
        await pg.evaluate(SET,['arrBy',''])
        ok=await until(pg,"()=>!(planRoute.dt instanceof Date)&&$('rinfo').textContent.startsWith('Trasa:')",20000)
        sp=await say(pg,'kiedy najlepiej wyjechać')
        t('bez godziny przyjazdu – po staremu („… możesz jechać od razu.”)',ok and sp==['Na trasie nie ma przejazdów kolejowych – możesz jechać od razu.'],(ok,sp))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
