# Wersja 453: „Lista przejazdów” – przy każdym przejeździe przybliżona godzina przejazdu (teraz albo o wybranej godzinie wyjazdu), odświeżana
import asyncio,sys,os,json,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v453.html');VER=os.environ.get('VER','wersja 453')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
STUB="""()=>{xStaticRoute=async P=>{const at=f=>P[Math.min(P.length-1,Math.floor(P.length*f))];
  return {elements:[.2,.6].map((f,i)=>{const a=at(f);return {type:'node',id:9800+i,lat:a[0],lon:a[1],tags:{railway:'level_crossing','crossing:barrier':'full'}}}),full:true}}}"""
# oczekiwane godziny liczone niezależnie od aplikacji: początek (teraz albo wyjazd) + czas jazdy do przejazdu z profilu trasy
EXP="""(dep)=>{const R=route,L=[...$('rxList').querySelectorAll('.xt')].map(e=>+e.dataset.al),f=s=>new Date(s*1000).toLocaleTimeString('pl-PL',{hour:'2-digit',minute:'2-digit'});
  const b=dep?dep/1000:Date.now()/1000+clkOff;return L.map(al=>{const x=b+routeT(R,al)-(dep?0:routeT(R,R.along||0));return [f(x-60),f(x),f(x+60)]})}"""   # lista liczona do 30 s wcześniej (co 30 s) – minuta w tył też dobra
GOT="()=>[...$('rxList').querySelectorAll('.rxr')].map(b=>[b.querySelector('.xt').textContent,b.getAttribute('aria-label')])"
def ok_times(got,exp):return len(got)==len(exp)>0 and all(g[0] in e and ('ok. '+g[0]) in g[1] for g,e in zip(got,exp))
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
        ok=await until(pg,"()=>!!$('rxDet')&&$('rxList').querySelectorAll('.xt').length===2")
        got=await pg.evaluate(GOT);exp=await pg.evaluate(EXP,0)
        t('wyjazd teraz – przy każdym przejeździe godzina przejazdu (także dla czytnika)',ok and ok_times(got,exp),(ok,got,exp))
        mx=lambda h:int(h[:2])*60+int(h[3:])
        t('godziny rosną z odległością',ok and (mx(got[1][0])-mx(got[0][0]))%1440<720,got)   # także przez północ (23:57 → 00:04)
        ps=await pg.evaluate("()=>{const R=route,a=R.along,al=+$('rxList').querySelector('.xt').dataset.al;R.along=al+50;const r=[xEtaTxt(R,al),xEtaTxt(R,al+100)];R.along=a;return r}")
        t('przejazd już minięty (auto dalej na trasie) – bez godziny',ps[0]=='' and len(ps[1])==5,ps)
        await pg.evaluate("()=>{Date.now=(n=>()=>n()+10*60000)(Date.now.bind(Date))}");await pg.wait_for_timeout(31500)
        got2=await pg.evaluate(GOT);exp2=await pg.evaluate(EXP,0)
        t('po 10 min (wyjazd nadal „teraz”) – godziny odświeżone',ok_times(got2,exp2) and got2[0][0]!=got[0][0],(got,got2,exp2))
        dep=datetime.datetime.now()+datetime.timedelta(days=1)
        dep=dep.replace(hour=8,minute=0,second=0,microsecond=0)
        await pg.evaluate("(v)=>{const e=$('dep');e.value=v;e.dispatchEvent(new Event('change',{bubbles:true}))}",dep.strftime('%Y-%m-%dT%H:%M'))
        ok=await until(pg,"()=>planRoute.dt instanceof Date&&!!$('rxDet')&&$('rxList').querySelectorAll('.xt').length===2&&$('rxList').querySelector('.xt').textContent.startsWith('08:')",20000)
        got3=await pg.evaluate(GOT);exp3=await pg.evaluate(EXP,int(dep.timestamp()*1000))
        t('wyjazd o wybranej godzinie (jutro 08:00) – godziny od niej',ok and ok_times(got3,exp3),(ok,got3,exp3))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
