# Wersja 448: widok całej trasy – przejazdy na trasie jako kropki; pełny znak z podpisem tylko dla przejazdu do 300 m od auta
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v448.html');VER=os.environ.get('VER','wersja 448')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
STUB="""(fr)=>{window.__xf=fr;xStaticRoute=async P=>{const at=f=>P[Math.min(P.length-1,Math.floor(P.length*f))];
  return {elements:window.__xf.map((f,i)=>{const a=at(f);return {type:'node',id:9500+i,lat:a[0],lon:a[1],tags:{railway:'level_crossing','crossing:barrier':'full'}}}),full:true}};
  window.__xm=new Set();window.__xd=new Set();const d=drawXDot,m=drawXMark;drawXDot=function(o){try{window.__xd.add(o.c.id)}catch(e){}return d.apply(this,arguments)};drawXMark=function(o){try{window.__xm.add(o.c.id)}catch(e){}return m.apply(this,arguments)}}"""
DRAWN="async()=>{window.__xm=new Set();window.__xd=new Set();await new Promise(r=>setTimeout(r,800));return [[...window.__xm].filter(i=>i>=9500&&i<9510).sort(),[...window.__xd].filter(i=>i>=9500&&i<9510).sort()]}"
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def mapview(pg,fr):
    await pg.evaluate(STUB,fr)
    await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
    await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
    ok=await until(pg,f"()=>!!route&&Array.isArray(route.xs)&&route.xs.length==={len(fr)}&&!!document.querySelector('#altlist .alt')")
    await pg.click('#pkMap');await pg.wait_for_timeout(2200)
    return ok
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=1,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        ok=await mapview(pg,[.05,.45,.7])
        dd=await pg.evaluate("()=>route.xs.map(c=>Math.round(dist(last.lat,last.lon,c.lat,c.lon)))")
        r=await pg.evaluate(DRAWN)
        t('trasa na mapie: przejazdy (najbliższy ok. 1–2 km) jako kropki, bez znaku z podpisem',ok and 300<dd[0]<1800 and r==[[],[9500,9501,9502]],(ok,dd,r))
        cov=await pg.evaluate("""()=>{const B=window.__altLb||[],X=[];const S=new Set();for(const r of (planRoute.alts||[planRoute.r]))for(const c of (Array.isArray(r.xsN)?r.xsN:[]))if(!S.has(c.id)){S.add(c.id);X.push(c)}
          for(const c of route.xs)if(!S.has(c.id)){S.add(c.id);X.push(c)}
          const bad=[];for(const b of B)for(const c of X){const q=proj(c.lat,c.lon);if(q&&q.x>b.x-5&&q.x<b.x+b.w+5&&q.y>b.y-5&&q.y<b.y+b.h+5)bad.push([b.i,c.id])}return [B.length,bad]}""")
        t('etykiety tras omijają kropki przejazdów, gdy na trasie jest wolne miejsce (tu – gęsto: najwyżej jedna kropka pod etykietą)',cov[0]>=2 and len(cov[1])<=1,cov)
        zo=await pg.evaluate("""()=>{const s=String(drawMarkers);return [s.indexOf('altLabels()'),s.indexOf('for(const o of list)')]}""")
        t('etykiety tras rysowane nad kropkami i szpilkami (po nich)',zo[0]>zo[1]>0,zo)
        await pg.click('#pkMapBack');await pg.wait_for_timeout(300);await pg.evaluate("()=>{$('pickx').click()}");await pg.wait_for_timeout(400)
        ok=await mapview(pg,[.004,.45])
        dd=await pg.evaluate("()=>route.xs.map(c=>Math.round(dist(last.lat,last.lon,c.lat,c.lon)))")
        r=await pg.evaluate(DRAWN)
        t('przejazd tuż przy aucie (do 300 m) – pełny znak jak dotąd, dalszy – kropka',ok and dd[0]<300 and r==[[9500],[9501]],(ok,dd,r))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
