# Wersja 481: zaplanowany wyjazd – „wyjazd o HH:MM (3 min później/wcześniej) omija je wg rozkładu” i przycisk „Ustaw wyjazd na HH:MM”;
# przy „Przyjazd na godzinę” – tylko wcześniej i bez przycisku; nie bliżej niż za 6 min; głosem „kiedy najlepiej wyjechać”
import asyncio,sys,os,json,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v481.html');VER=os.environ.get('VER','wersja 481')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
# pociągi przy przejeździe A: __o – przesunięcia (s) względem chwili, w której auto będzie tam przy wyjeździe z planu; __T ustawiane przez test
# po wyznaczeniu trasy (arm), potem prognoza od nowa (route.fcRun) – bez wyścigu z rysowaniem mapy i odświeżaniem
STUB="""()=>{xStaticRoute=async P=>{const at=f=>P[Math.min(P.length-1,Math.floor(P.length*f))];window.__xy=window.__xy||[at(.3),at(.7)];
  return {elements:window.__xy.map((a,i)=>({type:'node',id:9600+i,lat:a[0],lon:a[1],tags:{railway:'level_crossing','crossing:barrier':'full'}})),full:true}};
  gtfs=[];window.__T=null;xDepartures=(c,n)=>{if(c.id!==9600||window.__T==null)return [];
    return window.__o.map(x=>({t:window.__T+x,late:0,name:'IC 6101 → Kraków Główny',live:false,along:null,sp:null})).slice(0,n||8)}}"""
ARM="""(o)=>{window.__o=o;const R=route,c=R.xs.find(x=>x.id===9600),m=projRoute(R,c.lat,c.lon,0,R.pts.length-2);
  window.__T=(planRoute.dt instanceof Date?planRoute.dt.getTime()/1000:nowT()-routeT(R,R.along||0))+routeT(R,m.along);$('rxinfo').textContent='';route.fcRun()}"""
async def arm(pg,o,cond="()=>/możliwy pociąg|brak pociągów/.test($('rxinfo').textContent)"):
    await pg.evaluate(ARM,o)
    ok=await until(pg,cond,10000);await pg.wait_for_timeout(200);return ok
HM="(s)=>new Date(s*1000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'})"
async def say(pg,txt,wait=400):
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>window.voiceCmd(x)",txt);await pg.wait_for_timeout(wait)
    return await pg.evaluate("()=>window.__sp.slice()")
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
def dstr(d):return d.strftime('%Y-%m-%dT%H:%M')
async def setf(pg,id,v):
    await pg.evaluate("()=>{window.__o=[];window.__T=null}")
    await pg.evaluate("([id,v])=>{const e=$(id);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))}",[id,v])
DONE="()=>planRoute.dt instanceof Date&&!!$('rxDet')&&/możliwy pociąg|brak pociągów/.test($('rxinfo').textContent)"
async def st(pg):
    return await pg.evaluate("()=>({tx:$('rxinfo').textContent,btn:($('rxinfo').querySelector('.fcGo')||{}).textContent||null,dt:planRoute.dt instanceof Date?planRoute.dt.getTime()/1000:null,dep:$('dep').value,arr:$('arrBy').value})")
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate(STUB);await pg.evaluate("()=>{window.__o=[];window.__T=null}")
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        await until(pg,"()=>!!$('rxDet')&&$('rxinfo').textContent.length>0")
        # 1) wyjazd za 40 min, pociąg w chwili przejazdu – 3 min później go omija
        d1=(datetime.datetime.now()+datetime.timedelta(minutes=40)).replace(second=0,microsecond=0)
        await setf(pg,'dep',dstr(d1))
        ok=await until(pg,DONE+f"&&planRoute.dt.getMinutes()==={d1.minute}",20000)
        ok=ok and await arm(pg,[20])
        r=await st(pg);e=await pg.evaluate(HM,r['dt']+180) if r['dt'] else None
        t('wyjazd zaplanowany – „wyjazd o HH:MM (3 min później) omija je wg rozkładu”',ok and 'możliwy pociąg przy 1 przejeździe' in r['tx'] and f'wyjazd o {e} (3 min później) omija je wg rozkładu' in r['tx'],(ok,r,e))
        t('… i przycisk „Ustaw wyjazd na HH:MM”',r['btn']==f'Ustaw wyjazd na {e}',(r['btn'],e))
        sp=await say(pg,'kiedy najlepiej wyjechać')
        e0=await pg.evaluate(HM,r['dt']) if r['dt'] else None
        t('głosem: „Przy wyjeździe o … możliwy pociąg przy jednym przejeździe. Wyjazd o … je omija.”',sp==[f'Przy wyjeździe o {e0} możliwy pociąg przy jednym przejeździe. Wyjazd o {e} je omija.'],(sp,e0,e))
        # 2) dotknięcie – wyjazd ustawiony, prognoza od nowa (te same pociągi): brak pociągów, przycisk znika
        dt1=r['dt']
        await pg.evaluate("()=>{const b=$('rxinfo').querySelector('.fcGo');if(b)b.click()}")
        ok=await until(pg,f"()=>planRoute.dt instanceof Date&&planRoute.dt.getTime()/1000==={(dt1 or 0)+180}&&!!$('rxDet')&&$('rxinfo').textContent.includes('brak pociągów w Twoim czasie przejazdu')",20000)
        r2=await st(pg)
        t('po dotknięciu: wyjazd o tej godzinie, „brak pociągów”, bez przycisku',ok and r2['dep'].endswith('T'+str(e)) and not r2['btn'],(ok,r2,e))
        # 3) później też pociąg – wcześniej
        d3=(datetime.datetime.now()+datetime.timedelta(minutes=45)).replace(second=0,microsecond=0)
        await setf(pg,'dep',dstr(d3))
        ok=await until(pg,DONE+f"&&planRoute.dt.getMinutes()==={d3.minute}",20000)
        ok=ok and await arm(pg,[20,200])
        r=await st(pg);e=await pg.evaluate(HM,r['dt']-180) if r['dt'] else None
        t('pociąg i 3 min później – „wyjazd o HH:MM (3 min wcześniej) omija je” i przycisk',ok and f'wyjazd o {e} (3 min wcześniej) omija je wg rozkładu' in r['tx'] and r['btn']==f'Ustaw wyjazd na {e}',(ok,r,e))
        # 4) wyjazd za ok. 8 min – wcześniejszy byłby bliżej niż za 6 min: tylko później
        now=datetime.datetime.now();d4=(now+datetime.timedelta(minutes=8,seconds=30)).replace(second=0,microsecond=0)
        await setf(pg,'dep',dstr(d4))
        ok=await until(pg,DONE+f"&&planRoute.dt.getMinutes()==={d4.minute}",20000)
        ok=ok and await arm(pg,[20,200])
        r=await st(pg);e=await pg.evaluate(HM,r['dt']+300) if r['dt'] else None
        t('wyjazd za ok. 8 min – nie wcześniej niż za 6 min: „wyjazd o HH:MM (5 min później)”',ok and f'wyjazd o {e} (5 min później) omija je wg rozkładu' in r['tx'] and 'wcześniej' not in r['tx'],(ok,r,e))
        # 5) przyjazd na godzinę – tylko wcześniej, bez przycisku
        await setf(pg,'dep','')
        a5=(datetime.datetime.now()+datetime.timedelta(minutes=75)).replace(second=0,microsecond=0)
        await setf(pg,'arrBy',dstr(a5))
        ok=await until(pg,DONE+"&&$('rinfo').textContent.startsWith('Wyjedź o ')",25000)
        ok=ok and await arm(pg,[-160,20])
        r=await st(pg);e=await pg.evaluate(HM,r['dt']-300) if r['dt'] else None
        t('„Przyjazd na godzinę” – „wyjazd o HH:MM (5 min wcześniej) omija je”, bez „później” i bez przycisku',ok and f'wyjazd o {e} (5 min wcześniej) omija je wg rozkładu' in r['tx'] and 'później' not in r['tx'] and not r['btn'],(ok,r,e))
        ok=await arm(pg,[-900,-600,-480,-300,-180,20,200])
        r=await st(pg)
        t('„Przyjazd na godzinę”, pociągi przy każdym wcześniejszym wyjeździe – bez propozycji (później się nie proponuje)',ok and 'możliwy pociąg' in r['tx'] and 'omija' not in r['tx'] and not r['btn'],(ok,r))
        # 6) wyjazd „teraz” – po staremu
        await setf(pg,'arrBy','')
        ok=await until(pg,"()=>!(planRoute.dt instanceof Date)&&!!$('rxDet')&&$('rxinfo').textContent.includes('brak pociągów')",25000)
        ok=ok and await arm(pg,[30,210,330],"()=>!!$('rxinfo').querySelector('.fcGo')")
        r=await st(pg)
        t('wyjazd teraz – nadal „wyjazd za ok. 8 min omija je” i przycisk',ok and 'wyjazd za ok. 8 min omija je wg rozkładu' in r['tx'] and bool(r['btn']) and r['btn'].startswith('Ustaw wyjazd na '),(ok,r))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
