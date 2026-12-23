# Wersja 446: etykiety tras do wyboru na mapie – liczba przejazdów kolejowych (z ikoną pociągu), gdy znana dla wszystkich tras; inaczej sam czas
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v446.html');VER=os.environ.get('VER','wersja 446')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
STUB="""()=>{window.__xsSlow=0;xStaticRoute=async P=>{const k=P.length%3+1,at=f=>P[Math.min(P.length-1,Math.floor(P.length*f))];
  if(window.__xsSlow&&P.length%2)await new Promise(r=>setTimeout(r,window.__xsSlow));
  return {elements:Array.from({length:k},(_,i)=>{const a=at(.2+i*.2);return {type:'node',id:9400+P.length*10+i,lat:a[0],lon:a[1],tags:{railway:'level_crossing','crossing:barrier':'full'}}}),full:true}}}"""
LB="()=>[(window.__altLb||[]).map(b=>[b.i,b.xn]),(planRoute.alts||[]).map(r=>Array.isArray(r.xsN)?r.xsN.length:null)]"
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
        ok=await until(pg,"()=>!!route&&(planRoute.alts||[]).length>=2&&planRoute.alts.every(r=>Array.isArray(r.xsN))")
        await pg.click('#pkMap');await pg.wait_for_timeout(1800)
        lb,cnt=await pg.evaluate(LB)
        t('etykiety tras: liczba przejazdów każdej trasy',ok and len(lb)==len(cnt)>=2 and all(x[1]==cnt[x[0]] for x in lb),(ok,lb,cnt))
        w=await pg.evaluate("()=>{const b=(window.__altLb||[])[0];return b?b.w:0}")
        t('etykieta szersza o ikonę i liczbę (mieści się na ekranie)',w>60 and all(0<=x['x'] and x['x']+x['w']<=390 for x in await pg.evaluate("()=>window.__altLb.map(b=>({x:b.x,w:b.w}))")),w)
        await pg.evaluate("()=>{const L=planRoute.alts;const r=L.find(x=>x!==planRoute.r);r.xsN=null;try{fitFly(false)}catch(e){}}");await pg.wait_for_timeout(1500)
        lb,cnt=await pg.evaluate(LB)
        t('liczba nieznana dla którejś trasy (np. jeszcze sprawdzana) – etykiety z samym czasem',None in cnt and lb and all(x[1] is None for x in lb),(lb,cnt))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
