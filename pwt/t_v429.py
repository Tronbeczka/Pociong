# Wersja 429: widok całej trasy (trasa na mapie z planera, przegląd trasy w jeździe) – przejazdy na trasie rysowane także po oddaleniu mapy;
# w zwykłej jeździe (mapa przy aucie) bez zmian
import asyncio,sys,os,json
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v429.html');VER=os.environ.get('VER','wersja 429')
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
STUB="""()=>{xStaticRoute=async P=>{const at=f=>P[Math.min(P.length-1,Math.floor(P.length*f))],a=at(.7),b=at(.2),c=at(.45);
  return {elements:[{type:'node',id:9101,lat:a[0],lon:a[1],tags:{railway:'level_crossing','crossing:barrier':'no','crossing:light':'no'}},
    {type:'node',id:9102,lat:b[0],lon:b[1],tags:{railway:'level_crossing','crossing:barrier':'full',tracks:'2'}},
    {type:'node',id:9103,lat:c[0],lon:c[1],tags:{railway:'level_crossing','crossing:light':'yes'}}],full:true}};
  window.__xd=new Set();const d=drawXDot,m=drawXMark;drawXDot=function(o){try{window.__xd.add(o.c.id)}catch(e){}return d.apply(this,arguments)};drawXMark=function(o){try{window.__xd.add(o.c.id)}catch(e){}return m.apply(this,arguments)}}"""
DRAWN="async()=>{window.__xd=new Set();await new Promise(r=>setTimeout(r,700));return [...window.__xd].filter(i=>i>=9101&&i<=9103).sort()}"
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
        ok=await until(pg,"()=>!!route&&!!route.xs&&route.xs.length===3&&!!document.querySelector('#altlist .alt')")
        await pg.click('#pkMap');await pg.wait_for_timeout(2200)
        zo=await pg.evaluate("()=>!xZoomOk()")
        d=await pg.evaluate(DRAWN)
        t('trasa na mapie z planera (mapa oddalona): wszystkie 3 przejazdy na trasie narysowane',ok and zo and d==[9101,9102,9103],(ok,zo,d))
        sc=await pg.evaluate("()=>{const L=[];for(const id of [9101,9102,9103]){const c=xAll.get(id);const q=proj(c.lat,c.lon);L.push(!!q&&q.x>0&&q.x<innerWidth&&q.y>0&&q.y<innerHeight)}return L}")
        t('… i leżą na ekranie',sc==[True,True,True],sc)
        await pg.click('#pkMapGo');await pg.wait_for_timeout(1500)
        await pg.evaluate("()=>{try{recenter()}catch(e){}}");await pg.wait_for_timeout(1500)
        d2=await pg.evaluate(DRAWN);fc=await pg.evaluate("()=>[!!freeCam,!!ovw]")
        t('jazda (mapa przy aucie): dalekie przejazdy na trasie – bez zmian (nie rysowane z daleka)',d2==[] and fc==[False,False],(d2,fc))
        await pg.evaluate("()=>routeOverview()");await pg.wait_for_timeout(2200)
        d3=await pg.evaluate(DRAWN);zo=await pg.evaluate("()=>!xZoomOk()")
        t('przegląd trasy w jeździe: przejazdy na trasie narysowane',zo and d3==[9101,9102,9103],(zo,d3))
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
