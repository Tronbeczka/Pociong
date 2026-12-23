# Wersja 410: dwa wyznaczenia trasy naraz – wynik starszego, który przyszedł później, nie nadpisuje nowszego (cel, godzina wyjazdu,
# komunikat); starsze wywołanie kończy się wynikiem nowszego
import asyncio,sys,os,json,datetime
sys.path.insert(0,'/tmp/pwt')
from h import *
APP=os.environ.get('APP','/tmp/app/v410.html');VER=os.environ.get('VER','wersja 410')
RACE="""async(dep)=>{const of=fetchRoute;let n=0;fetchRoute=async(...a)=>{const k=++n;if(k===1)await new Promise(r=>setTimeout(r,1500));return of(...a)};
  try{F.from.el.value='';F.from.pt=null;$('dep').value=dep;F.to.pt={lat:51.03,lon:16.77,label:'A'};F.to.el.value='A';const p1=planRoute();
  await new Promise(r=>setTimeout(r,150));$('dep').value='';F.to.pt={lat:51.12,lon:17.0,label:'B'};F.to.el.value='B';const p2=planRoute();
  const [r1,r2]=await Promise.all([p1,p2]);await new Promise(r=>setTimeout(r,300));
  return {r1,r2,end:[Math.round(endPt.lat*100),Math.round(endPt.lon*100)],dt:planRoute.dt?1:0,inf:$('rinfo').textContent.slice(0,9),n}}finally{fetchRoute=of}}"""
async def main():
    t=T()
    async with async_playwright() as p:
        b,pg,logs=await launch(p,w=390,h=844,dpr=2,lat=51.1079,lon=17.0385,app=APP,ls={'wxMap':'false','xhint':'true'})
        t('wersja',await pg.evaluate("()=>document.getElementById('ver').textContent")==VER)
        await goto(pg,51.1079,17.0385,hd=30,speed=0,zoom=1,tilt=50,wait=300)
        await pg.evaluate("()=>{showPlanner()}");await pg.wait_for_timeout(300)
        dep=(datetime.datetime.now()+datetime.timedelta(hours=2)).strftime('%Y-%m-%dT%H:%M')
        r=await pg.evaluate(RACE,dep)
        t('starsze wyznaczenie (A, z godziną wyjazdu) kończy się później – trasa, godzina i komunikat z nowszego (B)',r['end']==[5112,1700] and r['dt']==0 and r['inf'].startswith('Trasa:'),r)
        t('… oba wywołania kończą się wynikiem nowszego (powodzenie)',r['r1'] is True and r['r2'] is True and r['n']==2,r)
        err=[l for l in logs if 'pageerror' in l]
        t('bez błędów strony',not err,err[:3])
        await b.close()
    t.end()
asyncio.run(main())
