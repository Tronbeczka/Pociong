# Wersja 445: początek jazdy z trasą – raz zapowiedź przejazdów na trasie („Na trasie są 3 przejazdy kolejowe, w tym 1 bez zapór. Pierwszy za …”);
# bez niej: w podglądzie, drugi raz, po zmianie trasy, gdy pierwszy przejazd < 600 m, bez przejazdów, przy wyłączonych komunikatach o pociągach;
# krótkie komunikaty – „3 przejazdy kolejowe na trasie.”; ostrzeżenie przerywa zapowiedź (chatUntil); trasa z wybranego startu – bez zapowiedzi
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v445.html');VER=os.environ.get('VER','wersja 445')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
STUB="""(fr)=>{window.__xf=fr;xStaticRoute=async P=>{const at=f=>P[Math.min(P.length-1,Math.floor(P.length*f))];
  return {elements:window.__xf.map((f,i)=>{const a=at(f);return {type:'node',id:9300+i,lat:a[0],lon:a[1],tags:i===window.__xf.length-1?{railway:'level_crossing','crossing:barrier':'no','crossing:light':'no'}:{railway:'level_crossing','crossing:barrier':'full'}}}),full:true}}}"""
SUM="()=>window.__sp.filter(x=>/przejazd/.test(x)&&/(Na trasie|na trasie)/.test(x))"
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def preview(pg,n):
    await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
    await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
    return await until(pg,f"()=>!!route&&!rerouting&&Array.isArray(route.xs)&&route.xs.length==={n}&&$('rinfo').textContent.indexOf('Trasa:')>=0")
async def go(pg):
    await fix(pg,51.1079,17.0385,30,0);await pg.wait_for_timeout(200)
    await pg.evaluate("()=>{window.__sp=[]}");await pg.evaluate("()=>$('go').click()")
    for _ in range(4):await pg.wait_for_timeout(700);await fix(pg,51.1079,17.0385,30,0)   # odczyty GPS w czasie jazdy (co ok. sekundę)
async def end(pg):
    await pg.evaluate("()=>{try{voiceGo.stop()}catch(e){}if(route)$('closeNav').click();if($('pick').style.display!=='none')$('pickx').click()}");await pg.wait_for_timeout(500)
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await pg.evaluate("()=>{window.__sp=[];const o=speak;speak=function(x){window.__sp.push(x);return o.apply(this,arguments)}}")
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate(STUB,[.2,.45,.7])
        ok=await preview(pg,3);await pg.evaluate("()=>{window.__sp=[]}");await pg.wait_for_timeout(3500)
        s0=await pg.evaluate(SUM)
        t('podgląd w planerze (przed „Jedź”) – bez zapowiedzi',ok and s0==[],(ok,s0))
        exp=await pg.evaluate("()=>{const L=route.xs.map(c=>routeCross(c)).filter(m=>m&&m.off<40).map(m=>m.along).sort((a,b)=>a-b);return 'Na trasie są 3 przejazdy kolejowe, w tym 1 bez zapór. Pierwszy za '+kmSay(L[0],100)+'.'}")
        await go(pg);await pg.wait_for_timeout(4000)
        s1=await pg.evaluate(SUM);cu=await pg.evaluate("()=>chatUntil>Date.now()")
        t('„Jedź” – zapowiedź przejazdów na trasie (raz), ostrzeżenie może ją przerwać',s1==[exp] and cu,(s1,exp,cu))
        await pg.wait_for_timeout(4000);s2=await pg.evaluate(SUM)
        t('… bez powtórzenia',s2==[exp],s2)
        await pg.evaluate("()=>{window.__sp=[];const r=planRoute.r;setRoute(r.geometry.coordinates,r.duration,r.steps,r.jam,r.delay,r.inc);loadRouteCrossings(route)}");await pg.wait_for_timeout(4000)
        s3=await pg.evaluate(SUM)
        t('nowa trasa w czasie jazdy (np. zmiana trasy) – bez zapowiedzi',s3==[],s3)
        await end(pg)
        await pg.evaluate(STUB,[.004,.5]);ok=await preview(pg,2)
        await go(pg);await pg.wait_for_timeout(4000);s4=await pg.evaluate(SUM)
        t('pierwszy przejazd bliżej niż 600 m – bez zapowiedzi (zaraz zwykłe ostrzeżenie)',ok and s4==[],(ok,s4))
        await end(pg)
        await pg.evaluate(STUB,[]);ok=await preview(pg,0)
        await go(pg);await pg.wait_for_timeout(4000);s5=await pg.evaluate(SUM)
        t('trasa bez przejazdów – bez zapowiedzi',ok and s5==[],(ok,s5))
        await end(pg)
        await pg.evaluate(STUB,[.3,.6]);ok=await preview(pg,2)
        await pg.evaluate("()=>{vbose='short'}")
        await go(pg);await pg.wait_for_timeout(4000);s6=await pg.evaluate(SUM)
        t('krótkie komunikaty – „2 przejazdy kolejowe na trasie.”',ok and s6==['2 przejazdy kolejowe na trasie.'],(ok,s6))
        await end(pg)
        await pg.evaluate("()=>{vbose='full';vcOff.Train=true}");ok=await preview(pg,2)
        await go(pg);await pg.wait_for_timeout(4000);s7=await pg.evaluate(SUM)
        t('wyłączone komunikaty o pociągach – bez zapowiedzi',ok and s7==[],(ok,s7))
        await end(pg)
        await pg.evaluate("()=>{vcOff.Train=false}");await pg.evaluate(STUB,[.6]);ok=await preview(pg,1)
        await go(pg);await pg.wait_for_timeout(4000);s8=await pg.evaluate(SUM)
        t('jeden przejazd (bez zapór) – „Na trasie jest jeden przejazd kolejowy, bez zapór – za …”',ok and len(s8)==1 and s8[0].startswith('Na trasie jest jeden przejazd kolejowy, bez zapór – za '),(ok,s8))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
