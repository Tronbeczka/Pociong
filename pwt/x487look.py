# Wersja 487: wygląd zdania nad listą przejazdów z „wyjazd o HH:MM (3 min później) omija je” i przyciskiem (wyjazd zaplanowany), 320 i 390 px, dzień i noc
import asyncio,sys,os,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=sys.argv[1]
SUG="(a)=>{showSug([{title:a[0],sub:'Wrocław',label:a[0]+', Wrocław',lat:a[1],lon:a[2]}],'to');$('sug').firstChild.click()}"
STUB="""()=>{xStaticRoute=async P=>{const at=f=>P[Math.min(P.length-1,Math.floor(P.length*f))];window.__xy=window.__xy||[at(.3),at(.7)];
  return {elements:window.__xy.map((a,i)=>({type:'node',id:9600+i,lat:a[0],lon:a[1],tags:{railway:'level_crossing','crossing:barrier':'full'}})),full:true}};
  gtfs=[];window.__T=null;xDepartures=(c,n)=>{if(c.id!==9600||window.__T==null)return [];
    return window.__o.map(x=>({t:window.__T+x,late:0,name:'IC 6101 → Kraków Główny',live:false,along:null,sp:null})).slice(0,n||8)}}"""
ARM="""(o)=>{window.__o=o;const R=route,c=R.xs.find(x=>x.id===9600),m=projRoute(R,c.lat,c.lon,0,R.pts.length-2);
  window.__T=(planRoute.dt instanceof Date?planRoute.dt.getTime()/1000:nowT()-routeT(R,R.along||0))+routeT(R,m.along);$('rxinfo').textContent='';route.fcRun()}"""
async def until(pg,cond,ms=30000):
    for _ in range(ms//250):
        if await pg.evaluate(cond):return True
        await pg.wait_for_timeout(250)
    return False
async def one(p,w,h,night,arr):
    b,pg,logs=await launch(p,w=w,h=h,dpr=2,lat=51.1079,lon=17.0385,app=APP,night=night,ls={'wxMap':'false','xhint':'true','hint104':'1'})
    await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
    await pg.evaluate(STUB)
    await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
    await pg.evaluate(SUG,['Kąty Wrocławskie',51.03,16.77])
    await until(pg,"()=>!!$('rxDet')&&$('rxinfo').textContent.length>0")
    d=(datetime.datetime.now()+datetime.timedelta(minutes=75 if arr else 40)).replace(second=0,microsecond=0)
    await pg.evaluate("([id,v])=>{const e=$(id);e.value=v;e.dispatchEvent(new Event('input',{bubbles:true}));e.dispatchEvent(new Event('change',{bubbles:true}))}",['arrBy' if arr else 'dep',d.strftime('%Y-%m-%dT%H:%M')])
    await until(pg,"()=>planRoute.dt instanceof Date&&!!$('rxDet')&&/brak pociągów|możliwy/.test($('rxinfo').textContent)",25000)
    await pg.evaluate(ARM,[-160,20] if arr else [20])
    await until(pg,"()=>/omija/.test($('rxinfo').textContent)",8000)
    await pg.evaluate("()=>$('rxinfo').scrollIntoView({block:'center'})");await pg.wait_for_timeout(400)
    out=f'/tmp/shots/x487_{w}_{"n" if night else "d"}_{"arr" if arr else "dep"}.png'
    await pg.screenshot(path=out)
    r=await pg.evaluate("""()=>{const e=$('rxinfo'),b=e.querySelector('.fcGo'),R=e.getBoundingClientRect(),q=b&&b.getBoundingClientRect();
      return {tx:e.textContent,w:Math.round(R.width),sw:e.scrollWidth,cw:e.clientWidth,btn:q?[Math.round(q.left),Math.round(q.right),Math.round(q.height)]:null,vw:innerWidth}}""")
    print(out,r)
    await b.close()
async def main():
    os.makedirs('/tmp/shots',exist_ok=True)
    async with async_playwright() as p:
        for w,h in [(320,640),(390,844)]:
            for night in (False,True):
                await one(p,w,h,night,False)
        await one(p,320,640,False,True)
asyncio.run(main())
