# Wersja 455: głos – „ile do przejazdu”, „jak daleko do przejazdu”, „kiedy / o której będę na przejeździe”: najbliższy przejazd na trasie – za ile
# i o której (gdy wg rozkładu możliwy pociąg – „możliwe czekanie”); „czy będę czekać na przejeździe”, „czy zdążę przed pociągiem” – zawsze o pociągu;
# „ile przejazdów” nadal liczba; „jak daleko do celu” nadal cel
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v455.html');VER=os.environ.get('VER','wersja 455')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
STUB="""()=>{xStaticRoute=async P=>{const at=f=>P[Math.min(P.length-1,Math.floor(P.length*f))];
  return {elements:[.3,.7].map((f,i)=>{const a=at(f);return {type:'node',id:9700+i,lat:a[0],lon:a[1],tags:{railway:'level_crossing','crossing:barrier':'full'}}}),full:true}}}"""
# najbliższy przejazd na trasie: odległość (jak w zdaniu) i godzina – liczone niezależnie od aplikacji
EXP="""()=>{const R=route,al=R.along||0,L=R.xs.map(c=>({c,m:routeCross(c)})).filter(x=>x.m&&x.m.off<20&&x.m.along>al-15).sort((a,b)=>a.m.along-b.m.along),x=L[0];
  const hh=s=>new Date(s*1000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'}),eta=nowT()+Math.max(0,routeT(R,x.m.along)-routeT(R,al));
  return {d:kmSay(Math.max(0,x.m.along-al),50),h:[hh(eta),hh(eta-60),hh(eta+60)],eta,id:x.c.id}}"""
GT="""(off)=>{for(const k in slXC)delete slXC[k];gtfs=[];window.__off=off;
  xDepartures=c=>{const R=route,m=projRoute(R,c.lat,c.lon,0,R.pts.length-2),eta=nowT()+Math.max(0,routeT(R,m.along)-routeT(R,R.along||0)),t=eta+window.__off;
    window.__tt=new Date(t*1000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'});return [{t,late:0,name:'IC 6101 → Kraków Główny',live:false,along:null,sp:null}]}}"""
async def say(pg,txt,wait=400):
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("(x)=>window.voiceCmd(x)",txt);await pg.wait_for_timeout(wait)
    return await pg.evaluate("()=>window.__sp.slice()")
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
def head(sp,e,nb=False):   # „Najbliższy przejazd kolejowy za …, około HH:MM[, bez zapór].” – godzina z dokładnością do minuty (granica minuty)
    return [f"Najbliższy przejazd kolejowy za {e['d']}, około {h}{', bez zapór' if nb else ''}." for h in e['h']]
def starts(sp,e,nb=False):
    return len(sp)==1 and any(sp[0].startswith(x) for x in head(sp,e,nb))
def rest(sp,e,nb=False):
    for x in head(sp,e,nb):
        if len(sp)==1 and sp[0].startswith(x):return sp[0][len(x):]
    return None
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate("()=>{window.__nx=nearestX;nearestX=()=>({d:2040,lat:last.lat,lon:last.lon,id:'x'})}")
        sp=await say(pg,'ile do przejazdu')
        t('bez trasy: „ile do przejazdu” – najbliższy przejazd (dotąd: liczba przejazdów)',sp==['Najbliższy przejazd kolejowy za 2 kilometry'],sp)
        sp=await say(pg,'czy będę czekać na przejeździe')
        t('bez trasy: „czy będę czekać…” – odległość i „bez wyznaczonej trasy nie wiem…”',sp==['Najbliższy przejazd kolejowy za 2 kilometry. Bez wyznaczonej trasy nie wiem, kiedy tam będziesz – patrz na sygnalizację i rogatki.'],sp)
        await pg.evaluate("()=>{nearestX=()=>null}")
        sp=await say(pg,'jak daleko do przejazdu')
        t('bez trasy i bez przejazdów w pobliżu',sp==['Nie widzę przejazdów kolejowych w pobliżu'],sp)
        await pg.evaluate("()=>{nearestX=window.__nx}")
        await pg.evaluate(STUB)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
        ok=await until(pg,"()=>!!route&&!rerouting&&Array.isArray(route.xs)&&route.xs.length===2&&$('rinfo').textContent.indexOf('Trasa:')>=0")
        for ph in ('ile do przejazdu','jak daleko do przejazdu','kiedy będę na przejeździe','o której dojadę do przejazdu'):
            sp=await say(pg,ph);e=await pg.evaluate(EXP)
            t(f'z trasą, bez rozkładu: „{ph}” – „Najbliższy przejazd kolejowy za …, około HH:MM.”',ok and starts(sp,e) and rest(sp,e)=='',(ok,sp,e))
        sp=await say(pg,'czy będę czekać na przejeździe');e=await pg.evaluate(EXP)
        r=rest(sp,e)
        t('„czy będę czekać na przejeździe” bez rozkładu – „Rozkład jazdy … – patrz na sygnalizację i rogatki.”',r in (' Rozkład jazdy jest niedostępny – patrz na sygnalizację i rogatki.',' Rozkład jazdy jeszcze się wczytuje – patrz na sygnalizację i rogatki.'),(sp,e))
        await pg.evaluate(GT,20)
        sp=await say(pg,'czy zdążę przed pociągiem');e=await pg.evaluate(EXP);tt=await pg.evaluate("()=>window.__tt")
        t('pociąg 20 s po nas: „… Według rozkładu możliwe czekanie – pociąg około HH:MM.”',rest(sp,e)==f' Według rozkładu możliwe czekanie – pociąg około {tt}.',(sp,e,tt))
        sp=await say(pg,'ile do przejazdu');e=await pg.evaluate(EXP)
        t('… „ile do przejazdu” – też ostrzega o możliwym czekaniu',rest(sp,e)==f' Według rozkładu możliwe czekanie – pociąg około {tt}.',(sp,e,tt))
        await pg.evaluate(GT,600)
        sp=await say(pg,'czy przejazd będzie zamknięty');e=await pg.evaluate(EXP)
        t('pociąg 10 min później: „… nie ma tam pociągu pasażerskiego – towarowych nie widać…”',rest(sp,e)==' Według rozkładu w tym czasie nie ma tam pociągu pasażerskiego – towarowych nie widać, więc patrz na sygnalizację.',(sp,e))
        sp=await say(pg,'kiedy będę na przejeździe');e=await pg.evaluate(EXP)
        t('… „kiedy będę na przejeździe” – bez zdania o pociągu',rest(sp,e)=='',(sp,e))
        await pg.evaluate("()=>{const R=route,al=R.along||0;R.xs.map(c=>({c,m:routeCross(c)})).sort((a,b)=>a.m.along-b.m.along)[0].c.nb=true}")
        sp=await say(pg,'ile do przejazdu');e=await pg.evaluate(EXP)
        t('przejazd bez zapór – „…, bez zapór.”',starts(sp,e,True) and rest(sp,e,True)=='',(sp,e))
        sp=await say(pg,'ile przejazdów')
        t('„ile przejazdów” – nadal liczba',sp==['Na trasie zostały 2 przejazdy kolejowe'],sp)
        sp=await say(pg,'czy zdążę na pociąg')
        t('„czy zdążę na pociąg” – nie o przejeździe',len(sp)==1 and not sp[0].startswith('Najbliższy przejazd'),sp)
        sp=await say(pg,'jak daleko do celu');et=await pg.evaluate("()=>etaText()")
        t('„jak daleko do celu” – nadal cel',len(sp)==1 and et and sp[0][:14]==et[:14],(sp,et))
        await pg.evaluate("()=>{const al=route.along;route.along=route.len-5;window.__sp=[];window.voiceCmd('ile do przejazdu');route.along=al}");await pg.wait_for_timeout(300)
        sp=await pg.evaluate("()=>window.__sp.slice()")
        t('za ostatnim przejazdem: „Na trasie nie zostały już przejazdy kolejowe”',sp==['Na trasie nie zostały już przejazdy kolejowe'],sp)
        vh=await pg.evaluate("()=>['Ile do przejazdu?','Czy będę czekać na przejeździe?'].map(x=>VHELP.flat().includes(x))")
        t('pomoc głosowa – „Ile do przejazdu?”, „Czy będę czekać na przejeździe?”',vh==[True,True],vh)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
